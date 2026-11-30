import csv, json, re
from pathlib import Path

class Tools:
    def __init__(self,data_dir,retrieval='fixture-lexical'):
        self.root=Path(data_dir);self.retrieval=retrieval
        self.scenario=json.loads((self.root/'scenario.json').read_text(encoding='utf-8'))
    def rows(self,name):
        with (self.root/name).open(encoding='utf-8') as f:return list(csv.DictReader(f))
    def execute(self,name,args,participant):
        if not isinstance(args,dict):raise ValueError('Arguments must be an object')
        allowed={'get_shipment':{'shipment_id'},'get_inventory':{'sku'},'get_demand':{'sku'},'search_policy':{'query'},'evaluate_bridge_options':{'scenario_id'}}
        if name not in allowed or set(args)!=allowed[name]:raise ValueError('Unknown tool or invalid argument properties')
        if name=='get_shipment':
            if args['shipment_id']!='SH-204':raise ValueError('Shipment outside permitted fixture')
            return json.loads((self.root/'shipment.json').read_text())
        if name in ('get_inventory','get_demand'):
            if args['sku']!='TRAIL-750':raise ValueError('SKU outside permitted fixture')
            return {'scope':participant,'snapshot':'2026-11-29','rows':self.rows('inventory.csv' if name=='get_inventory' else 'demand.csv')}
        if name=='search_policy':
            query=args['query']
            if not isinstance(query,str) or not 1<=len(query)<=1000:raise ValueError('Invalid query')
            # Explicit lexical development retrieval; never labeled vector search.
            text=(self.root/'supplier-policy.md').read_text(encoding='utf-8')
            chunks=[s.strip() for s in text.split('\n\n') if len(s)>80]
            words=set(re.findall(r'\w+',query.lower()))
            ranked=sorted(chunks,key=lambda s:len(words&set(re.findall(r'\w+',s.lower()))),reverse=True)[:3]
            return {'backend':'fixture-lexical','scope':participant,'chunks':[{'source_id':'HR-SUP-01','version':'2026-11-29','text':s} for s in ranked]}
        if args['scenario_id']!='SH-204':raise ValueError('Scenario outside permitted fixture')
        stock={r['location']:int(r['on_hand_units'])-int(r['committed_units']) for r in self.rows('inventory.csv')}
        gap=max(0,6*20-stock['EAST']);options=[]
        for r in self.rows('bridge-options.csv'):
            units=int(r['units']);arrival=int(r['arrival_start_day']);freight=float(r['freight_usd'])
            donor_ok=r['source']=='SUPPLIER' or stock.get(r['source'],0)-(120 if r['source']=='WEST' else 0)>=units
            options.append({**r,'feasible': units>=gap and arrival*20<=stock['EAST'] and freight<=100 and donor_ok})
        best=min((x for x in options if x['feasible']),key=lambda x:float(x['freight_usd']),default=None)
        return {'east_gap_units':gap,'west_remaining_units':stock['WEST']-120,'options':options,'best_option':best,'executed':False}

SCHEMAS={
 'get_shipment':('Look up the approved fictional shipment.', 'shipment_id','SH-204'),
 'get_inventory':('Read current fixture inventory for all approved locations.','sku','TRAIL-750'),
 'get_demand':('Read fixture daily demand.','sku','TRAIL-750'),
 'search_policy':('Retrieve policy chunks and citations.','query',None),
 'evaluate_bridge_options':('Calculate approved bridge-option feasibility; recommendation only.','scenario_id','SH-204')}
TOOLS=[{'type':'function','function':{'name':name,'description':desc,'parameters':{'type':'object','properties':{key:{'type':'string',**({'enum':[value]} if value else {})}},'required':[key],'additionalProperties':False}}} for name,(desc,key,value) in SCHEMAS.items()]
