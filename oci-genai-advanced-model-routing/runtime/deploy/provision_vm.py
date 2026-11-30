"""OCI VM provisioning with an explicit plan/apply boundary and private state.

Run from an operator SDK environment. Never put config/state/key files in Git.
"""
import argparse,datetime,ipaddress,json,time
from pathlib import Path
import oci

p=argparse.ArgumentParser();p.add_argument('--config',type=Path,required=True);p.add_argument('--state',type=Path,required=True);p.add_argument('--apply',action='store_true');a=p.parse_args()
cfg=json.loads(a.config.read_text());state=json.loads(a.state.read_text()) if a.state.exists() else {}
assert cfg['max_daily_usd']<=25 and cfg['ocpus']==1 and cfg['memory_gbs']==8
assert cfg['operator_cidrs'] and all(ipaddress.ip_network(x).prefixlen>=24 for x in cfg['operator_cidrs'])
plan={'name':cfg['name'],'profile':cfg['profile'],'region':cfg['region'],'shape':'VM.Standard.A1.Flex','ocpus':1,'memory_gbs':8,'boot_gbs':50,
 'estimated_compute_ram_usd_per_day':.528,'infrastructure_allowance_usd_per_day':1,'application_inference_allowance_usd_per_day':2,
 'public_application_ports':False,'access':'SSH tunnel, existing operator CIDRs only','iam':'one instance-specific dynamic group and one compartment-scoped GenAI use policy','expires_after_hours':24}
print(json.dumps(plan,indent=2),flush=True)
if not a.apply:raise SystemExit(0)
c=oci.config.from_file(profile_name=cfg['profile']);c['region']=cfg['region']
net=oci.core.VirtualNetworkClient(c);compute=oci.core.ComputeClient(c);identity=oci.identity.IdentityClient(c)
a.state.parent.mkdir(parents=True,exist_ok=True)
def save(**values):
 state.update(values);a.state.write_text(json.dumps(state,indent=2));a.state.chmod(0o600)
if 'nsg_id' not in state:
 subnet=net.get_subnet(cfg['subnet_id']).data
 nsg=net.create_network_security_group(oci.core.models.CreateNetworkSecurityGroupDetails(compartment_id=cfg['compartment_id'],vcn_id=subnet.vcn_id,display_name=cfg['name'],freeform_tags={'purpose':'advanced-model-routing-pilot'})).data
 save(nsg_id=nsg.id)
 rules=[oci.core.models.AddSecurityRuleDetails(direction='INGRESS',protocol='6',source=cidr,source_type='CIDR_BLOCK',tcp_options=oci.core.models.TcpOptions(destination_port_range=oci.core.models.PortRange(min=22,max=22))) for cidr in cfg['operator_cidrs']]
 rules.append(oci.core.models.AddSecurityRuleDetails(direction='EGRESS',protocol='all',destination='0.0.0.0/0',destination_type='CIDR_BLOCK'))
 net.add_network_security_group_security_rules(nsg.id,oci.core.models.AddNetworkSecurityGroupSecurityRulesDetails(security_rules=rules))
if 'instance_id' not in state:
 details=oci.core.models.LaunchInstanceDetails(compartment_id=cfg['compartment_id'],availability_domain=cfg['availability_domain'],display_name=cfg['name'],shape='VM.Standard.A1.Flex',
  shape_config=oci.core.models.LaunchInstanceShapeConfigDetails(ocpus=1,memory_in_gbs=8),
  create_vnic_details=oci.core.models.CreateVnicDetails(subnet_id=cfg['subnet_id'],assign_public_ip=True,nsg_ids=[state['nsg_id']]),
  source_details=oci.core.models.InstanceSourceViaImageDetails(image_id=cfg['image_id'],boot_volume_size_in_gbs=50),
  metadata={'ssh_authorized_keys':Path(cfg['ssh_public_key']).read_text().strip(),'user_data':__import__('base64').b64encode(Path(cfg['cloud_init']).read_bytes()).decode()},
  freeform_tags={'purpose':'advanced-model-routing-pilot','owner':'workshop','expires-at':(datetime.datetime.now(datetime.timezone.utc)+datetime.timedelta(hours=24)).isoformat()})
 response=compute.launch_instance(details);save(instance_id=response.data.id,launch_request_id=response.headers.get('opc-request-id'))
# Narrow identity membership to this specific new VM.
if 'dynamic_group_id' not in state:
 group=identity.create_dynamic_group(oci.identity.models.CreateDynamicGroupDetails(compartment_id=c['tenancy'],name=cfg['name'],description='Single workshop VM GenAI identity',matching_rule="ALL {instance.id = '"+state['instance_id']+"'}")).data
 save(dynamic_group_id=group.id)
if 'policy_id' not in state:
 policy=identity.create_policy(oci.identity.models.CreatePolicyDetails(compartment_id=cfg['compartment_id'],name=cfg['name'],description='Single workshop VM scoped inference',statements=['Allow dynamic-group id '+state['dynamic_group_id']+' to use generative-ai-family in compartment id '+cfg['compartment_id']])).data
 save(policy_id=policy.id)
for _ in range(60):
 instance=compute.get_instance(state['instance_id']).data
 if instance.lifecycle_state=='RUNNING':break
 if instance.lifecycle_state in ('TERMINATING','TERMINATED'):raise SystemExit('VM launch failed; inspect recorded state')
 time.sleep(10)
else:raise SystemExit('VM still provisioning; state retained, do not create another VM')
vnics=compute.list_vnic_attachments(compartment_id=cfg['compartment_id'],instance_id=state['instance_id']).data
vnic=net.get_vnic(vnics[0].vnic_id).data
save(public_ip=vnic.public_ip,private_ip=vnic.private_ip,region=cfg['region'],compartment_id=cfg['compartment_id'],status='RUNNING')
print('VM running; protected resource state recorded. Connect only via approved SSH.',flush=True)
