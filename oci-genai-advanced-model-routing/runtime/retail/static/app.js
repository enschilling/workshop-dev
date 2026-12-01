'use strict';
const $=id=>document.getElementById(id);let stream=null,runId=null,seen=new Set(),environment=null;
const money=x=>x===null||x===undefined?'Unavailable':'$'+Number(x).toFixed(6);
async function api(path,options={}){const r=await fetch(path,{...options,headers:{'Content-Type':'application/json','X-Retail-Request':'1',...(options.headers||{})}});if(!r.ok){let b=await r.json().catch(()=>({}));throw new Error(typeof b.detail==='string'?b.detail:'Request failed ('+r.status+')');}return r.json();}
function el(tag,text,cls){const x=document.createElement(tag);if(text!==undefined)x.textContent=text;if(cls)x.className=cls;return x;}
function status(text){$('status').textContent=text;}
const isThresholdLab = () => $('case').value === 'bridge-threshold';
function syncLabControls(locked) {
  const lab = isThresholdLab();
  portfolio.controls(locked);
  $('threshold-lab').hidden = !lab;
  if (lab) {
    $('policy').value = 'switchyard';
    $('use-tools').checked = true;
  }
  $('policy').disabled = locked || lab;
  $('use-tools').disabled = locked || lab;
  $('live-threshold').disabled = locked;
}
$('replay-thresholds').onclick = async () => {
  const output = $('replay-decisions');
  try {
    const data = await api('/api/threshold-replay');
    output.replaceChildren(...data.decisions.map(d => {
      const reason = d.evidence?.source === 'dimensions'
        ? 'failure signal '+Number(d.evidence.confidence).toFixed(3)+' reached the threshold'
        : 'signal below threshold; efficient-first selection';
      return el('p',d.threshold.toFixed(2)+' → '+d.selected_model+' · '+reason);
    }));
  } catch (error) { output.textContent = error.message; }
};
function running(value){$('run').disabled=value;$('run').textContent=value?'Running…':'Run request →';$('cancel').disabled=!value;$('case').disabled=value;$('question').disabled=value;syncLabControls(value);}
async function loginState(){try{environment=await api('/api/environment');$('portfolio-option').hidden=$('portfolio-option').disabled=!environment.four_model_portfolio;flight.reset();$('inventory-open').hidden=!environment.inventory_summary;$('login').hidden=true;$('workspace').hidden=false;$('participant-label').textContent=environment.participant;$('evidence-banner').hidden=environment.evidence_origin!=='synthetic';$('environment').replaceChildren();for(const [k,v]of Object.entries({Evidence:environment.evidence_origin,Retrieval:environment.retrieval_backend,Identity:environment.identity_type,Revision:environment.source_revision})){$('environment').append(el('dt',k),el('dd',String(v)));}const rows=await refresh();const recent=rows.find(r=>['bridge','bridge-recovery','routine','spanish','custom','bridge-threshold'].includes(r.case_id) && (r.economics.attempts || ['queued','running'].includes(r.status)));if(environment.four_model_portfolio && new URLSearchParams(location.search).get('scenario')==='portfolio') { $('case').value='portfolio'; $('case').onchange(); } else if(recent && runId===null)await selectRun(recent.id);}catch(e){$('workspace').hidden=true;$('login').hidden=false;}}
$('login-form').addEventListener('submit',async e=>{e.preventDefault();$('login-error').textContent='';try{await api('/api/login',{method:'POST',body:JSON.stringify({participant:$('participant').value,password:$('password').value})});$('password').value='';await loginState();}catch(x){$('login-error').textContent=x.message;}});
$('signout').onclick=async()=>{portfolio.leave();if(stream)stream.close();stream=null;runId=null;$('question').value='';$('case').value='bridge';$('question-field').hidden=true;$('replay-decisions').replaceChildren();$('live-threshold').value='';syncLabControls(false);flight.reset();overview.clearRun();await api('/api/logout',{method:'POST',body:'{}'});await loginState();};
const labels={evidence_gate_requested:'Missing evidence requested',run_started:'Request accepted',routing_decided:'Model routing decision',model_started:'Model call started',model_completed:'Model call completed',usage_finalized:'Usage finalized',tool_completed:'Tool result',retrieval_completed:'Evidence retrieved',model_failed:'Model attempt failed',fallback_started:'Fallback started',run_completed:'Task completed',run_failed:'Task failed',run_cancelled:'Task cancelled'};
function addEvent(e){if(e.run_id!==runId||seen.has(e.event_id))return;seen.add(e.event_id);flight.observe(e);overview.event(e,seen.size);if(seen.size===1)$('trace').replaceChildren();let x=el('div',undefined,'event '+e.type),h=el('div',labels[e.type]||e.type,'event-head');let t=el('time',new Date(e.occurred_at).toLocaleTimeString());h.append(t);x.append(h);let d=e.selected_model||e.model||e.tool||e.message||e.reason||'';x.append(el('div',String(d),'description'));if(e.cost!==undefined)x.append(el('div',money(e.cost)+' · '+(e.usage_source||'unknown source'),'description'));let details=el('details'),sum=el('summary','Inspect event'),pre=el('pre',JSON.stringify(e,null,2));details.append(sum,pre);x.append(details);$('trace').append(x);$('trace').scrollTop=$('trace').scrollHeight;$('event-count').textContent=seen.size+' observed events';if(e.type==='usage_finalized')refreshRun(runId).catch(x=>status(x.message));if(e.type==='run_completed'||e.type==='run_failed'||e.type==='run_cancelled'){if(stream)stream.close();refreshRun(runId).then(refresh);}}
function showAnswer(r){$('answer').replaceChildren();
  if(r.case_id === 'custom') $('answer').append(el('h3','Your question'),el('p',r.question));
  if(!r.answer){$('answer').append(el('div',r.status==='failed'?'Task failed. Inspect trace; incurred costs are retained.':'Awaiting final answer…','empty'));return;}let value;try{value=JSON.parse(r.answer.replace(/^```json\s*|```$/g,''));}catch{}if(r.case_id!=='custom'&&value&&value.transfer_units!==undefined){$('answer').append(el('h3',value.recommendation||'Proposed bridge plan'));let grid=el('div',undefined,'answer-grid');for(const[label,v]of [['Transfer units',value.transfer_units],['Incremental freight','$'+value.freight_usd],['Source',value.source],['Arrival','Start of day '+value.arrival_start_day]]){let a=el('div',undefined,'fact');a.append(el('span',label),el('strong',String(v)));grid.append(a);}$('answer').append(grid,el('p','Policy: '+value.policy_id+' · '+value.policy_version),el('p','Assumptions: '+(value.assumptions||[]).join('; ')),el('p','Recommendation only · executed: '+String(value.executed)));}else $('answer').append(el('pre',r.answer));$('rubric').replaceChildren();if(r.verdict){let c=el('div',r.verdict.assessment,'checks');for(const[k,v]of Object.entries(r.verdict.checks||{}))c.append(el('span',(v?'✓ ':'× ')+k,v?'':'fail'));$('rubric').append(c);}}
async function refreshRun(id){const r=await api('/api/runs/'+id);if(runId!==id)return r;overview.run(r);status(r.status);running(!['completed','failed','cancelled'].includes(r.status));$('metric-calls').textContent=r.economics.attempts;$('metric-cost').textContent=money(r.economics.total_model_cost_usd);$('metric-coverage').textContent=r.economics.coverage+' coverage · subtotal '+money(r.economics.known_subtotal_usd);$('metric-latency').textContent=r.elapsed_ms? (r.elapsed_ms/1000).toFixed(1)+'s':'Running';showAnswer(r);$('export').hidden=false;$('export').href='/api/runs/'+id+'/export';return r;}
async function selectRun(id) {
  portfolio.leave();
  if ($('case').value === 'portfolio') { $('case').value = 'bridge'; syncLabControls(false); }
  if (stream) stream.close();
  stream = null;
  if (overview.active() === 'history-panel') overview.close();
  overview.clearRun();
  runId = id;
  seen = new Set();
  flight.reset();
  $('trace').replaceChildren();
  $('rubric').replaceChildren();
  $('event-count').textContent = '0 observed events';
  const r = await refreshRun(id);
  if (runId !== id) return;
  const optionText = (select, value) =>
    Array.from($(select).options).find(option => option.value === value)?.textContent || value;
  const caseName = optionText('case', r.case_id) + (r.threshold ? ' '+r.threshold.toFixed(2) : '');
  const policyName = optionText('policy', r.policy);
  flight.describe(caseName + ' · ' + policyName);$('current-run').textContent = 'Viewing ' + caseName + ' · ' + policyName;
  if (Array.from($('case').options).some(o => o.value === r.case_id)) {
    $('case').value = r.case_id;
    if (r.threshold) $('live-threshold').value = r.threshold.toFixed(2);
    if (r.case_id === 'custom') $('question').value = r.question;
    $('case').onchange();
  }
  if (Array.from($('policy').options).some(o => o.value === r.policy)) $('policy').value = r.policy;
  const source = new EventSource('/api/runs/' + id + '/events');
  stream = source;
  source.onmessage = message => {
    if (stream !== source) return;
    try { addEvent(JSON.parse(message.data)); }
    catch (error) { status(error.message); }
  };
  source.onerror = () => {
    if (stream === source && ['completed','failed','cancelled'].includes(r.status) && !r.attempts.length && r.case_id === 'access-check') {
      flight.complete();
      source.close();
    }
  };
}
$('run').onclick = async () => {
  if (portfolio.selected()) return portfolio.submit();
  const body = {case_id: $('case').value, policy: $('policy').value, use_tools: $('use-tools').checked};
  if (isThresholdLab()) {
    if (!$('live-threshold').value) {
      status('Choose a live threshold first.');
      $('live-threshold').focus();
      return;
    }
    body.threshold = Number($('live-threshold').value);
  }
  if (body.case_id === 'custom') {
    body.question = $('question').value.trim();
    if (!body.question) {
      status('Enter your question first.');
      $('question').focus();
      return;
    }
  }
  try {
    running(true);
    status('Starting');
    const result = await api('/api/runs', {method: 'POST', body: JSON.stringify(body)});
    await selectRun(result.id);
  } catch (error) {
    running(false);
    status(error.message);
  }
};
$('cancel').onclick=async()=>{try{await api('/api/runs/'+runId+'/cancel',{method:'POST',body:'{}'});status('Cancellation requested');}catch(e){status(e.message);}};
let comparisonSerial=0;
async function comparison(){const serial=++comparisonSerial;const custom = $('case').value === 'custom';
  const lab = isThresholdLab();
  const comparedCase = lab ? 'bridge-recovery' : custom || portfolio.selected() ? 'bridge' : $('case').value;
  $('comparison-scope').textContent = portfolio.selected() ? 'Guided SH-204 comparison. Four-model runs are excluded.' : lab ? 'Guided recovery comparison. Threshold experiments are excluded.' : custom ? 'Guided SH-204 comparison. Custom runs are excluded.' : 'Same case across all modes.';
  const data=await api('/api/comparisons/'+comparedCase+'?monthly_tasks='+encodeURIComponent($('volume').value||0));if(serial!==comparisonSerial)return;economics.compare(data);overview.policies(data);if(lab) $('mini-volume').textContent += ' · experiments excluded';if(portfolio.selected()) $('mini-volume').textContent += ' · four-model runs excluded';if(custom) $('mini-volume').textContent += ' · custom runs excluded';$('comparison').replaceChildren();for(const p of data.policies){let row=el('tr');for(const v of [p.policy,p.runs+' / '+p.successes,money(p.total_model_cost_usd),money(p.cost_per_success_usd),p.mean_latency_ms===null?'—':(p.mean_latency_ms/1000).toFixed(1)+'s',money(p.projected_monthly_model_usd),p.matched_configuration?money(p.model_cost_difference_usd)+' / '+(p.difference_percent===null?'—':p.difference_percent.toFixed(1)+'%'):'Not comparable'])row.append(el('td',String(v)));$('comparison').append(row);}$('comparison-notes').textContent=(data.excluded_incompatible_runs+' older incompatible runs excluded from this cohort. ')+(data.evidence_origin==='synthetic'?'Synthetic provider: no OCI savings claim. ':'')+data.policies.filter(p=>p.policy!=='baseline'&&p.matched_configuration).map(p=>p.policy+': '+(p.equal_critical_quality?'critical checks preserved':'QUALITY TRADEOFF')+'; projected monthly model-cost difference '+money(p.projected_monthly_difference_usd)+'.').join(' ');}
async function refresh(){const data=await api('/api/runs');if(portfolio.selected()){await portfolio.load();await comparison();return data;}overview.history(data);$('runs').replaceChildren();for(const r of data.slice(0,12)){let b=el('button',(r.case_id==='custom'?'Custom: '+r.question:r.threshold?'Threshold '+r.threshold.toFixed(2):r.case_id)+' · '+r.policy+' · '+r.status);b.onclick=()=>selectRun(r.id);$('runs').append(b);}await comparison();return data;}
$('refresh').onclick=()=>refresh().catch(e=>status(e.message));let volumeTimer;const updateVolume=()=>{clearTimeout(volumeTimer);if($('volume').value!=='' && $('volume').validity.valid)comparison().catch(e=>status(e.message));};$('volume').oninput=()=>{clearTimeout(volumeTimer);volumeTimer=setTimeout(updateVolume,220);};$('volume').onchange=updateVolume;$('case').onchange = () => {
  const switching = portfolio.selected() !== portfolio.open();
  if (switching) {
    if (stream) stream.close();
    stream=null; runId=null;
    portfolio.leave();
    flight.reset(); overview.clearRun();
    $('trace').replaceChildren(); $('answer').replaceChildren(); $('rubric').replaceChildren();
    $('event-count').textContent='0 observed events'; $('export').hidden=true;
    if (portfolio.selected()) portfolio.enter();
    else refresh().then(rows => {
      if (!portfolio.selected() && !runId) {
        const latest = rows.find(row => row.case_id === $('case').value);
        if (latest) selectRun(latest.id);
        else status('Ready');
      }
    }).catch(error=>status(error.message));
  }
  syncLabControls($('case').disabled);
  $('question-field').hidden = $('case').value !== 'custom';
  comparison().catch(error => status(error.message));
};
$('access-check').onclick=async()=>{try{const r=await api('/api/access-check',{method:'POST',body:'{}'});$('access-result').textContent='HTTP '+r.http_status+' · '+(r.expected_denial?'Expected denial verified':'UNEXPECTED authorization result')+' · '+r.inference_attempts+' inference attempts';}catch(e){$('access-result').textContent=e.message;}};
loginState();
