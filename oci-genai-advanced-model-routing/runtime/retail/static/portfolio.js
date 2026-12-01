'use strict';

const portfolio = (() => {
  const policies = {rules:'LiteLLM · explicit rules', switchyard:'Switchyard · four-way classifier', fixed:'Fixed · GPT-OSS-120B'};
  const candidates = ['openai/qwen3-1.7b','oci/google.gemini-2.5-flash-lite','oci/openai.gpt-oss-20b','oci/openai.gpt-oss-120b'];
  let guidedOptions, guidedPolicy, opened=false, ticket=0, timer, shown, previousCalls=[], finished=false;
  const selected = () => $('case').value === 'portfolio';
  function controls(locked) {
    const enabled = selected();
    for (const id of ['portfolio-task','portfolio-variant']) {
      $(id+'-field').hidden=!enabled;
      $(id).disabled=locked;
    }
    $('use-tools').closest('label').hidden=enabled;
    $('cancel').hidden=enabled;
    if (enabled && !guidedOptions) {
      guidedPolicy=$('policy').value;
      guidedOptions=Array.from($('policy').options);
      $('policy').replaceChildren(...Object.entries(policies).map(([key,text])=>new Option(text,key)));
    } else if (!enabled && guidedOptions) {
      $('policy').replaceChildren(...guidedOptions);
      $('policy').value=guidedPolicy;
      guidedOptions=null;
    }
  }
  function leave() {
    opened=false;
    ++ticket;
    clearTimeout(timer);
    shown=null;
    previousCalls=[];
    finished=false;
    $('portfolio-total').hidden=true;
  }
  function startView() {
    shown=null;
    previousCalls=[];
    finished=false;
    flight.reset();
    overview.clearRun();
    for (const id of ['trace','answer','rubric']) $(id).replaceChildren();
    $('export').hidden=true;
    $('event-count').textContent='0 recorded calls';
    $('portfolio-total').hidden=true;
    flight.map(true,$('policy').value,candidates);
  }
  function title(run) {
    const name=Array.from($('portfolio-task').options).find(o=>o.value===run.case)?.text || run.case;
    return name+' · Variant '+String.fromCharCode(65+run.variant)+' · '+policies[run.policy];
  }
  function draw(run,live) {
    const heading=title(run);
    if (shown && (shown!==heading || (finished && !live))) startView();
    if (!shown) {
      flight.map(true,run.policy,run.candidates || candidates);
      shown=heading;
    }
    flight.describe(heading);
    $('current-run').textContent='Viewing '+heading;
    const calls=run.calls || [];
    calls.forEach((call,i)=>{
      const old=previousCalls[i];
      const role=call.kind==='judge'?'Classifier':'Answer';
      const key='portfolio-'+i;
      if (call.model && !old?.model) {
        flight.observe({type:'routing_decided',selected_model:call.model,call_role:role,engine:policies[run.policy],
          evidence:{source:role==='Classifier'?'Select the answer model':run.reason}});
        flight.observe({type:'model_started',model:call.model,attempt_id:key});
      }
      if (call.model && call.status!=='pending' && old?.status!==call.status) {
        flight.observe({type:call.status==='completed'?'model_completed':'model_failed',attempt_id:key,model:call.model,error_type:call.error});
        flight.observe({type:'usage_finalized',id:key,model:call.model,cost:call.model_usd,
          input_tokens:call.input_tokens,output_tokens:call.output_tokens,elapsed_ms:call.seconds*1000});
      }
    });
    previousCalls=calls;
    if (!live) {
      flight.observe({type:run.status==='failed'?'run_failed':'run_completed',verdict:{passed:run.passed}});
      flight.complete();
      finished=true;
    }
    $('trace').replaceChildren(...calls.map(call=>{
      const item=el('div',undefined,'event');
      item.append(el('strong',(call.kind==='judge'?'Classifier':'Answer')+' · '+(call.model || 'Unavailable')),
        el('p',call.status+' · '+money(call.model_usd)+' model usage'));
      if(call.kind!=='judge' && run.reason)item.append(el('p',run.reason));
      return item;
    }));
    $('event-count').textContent=calls.length+' recorded calls';
    $('mini-events').textContent=calls.length+' calls';
    $('mini-last').textContent=run.reason || (live?'Routing request…':run.error || 'Recorded model calls');
    const fees=calls.filter(c=>Number.isFinite(c.model_usd));
    const subtotal=fees.reduce((sum,c)=>sum+c.model_usd,0);
    $('metric-cost').textContent=fees.length?money(subtotal):'—';
    $('metric-calls').textContent=calls.length+' calls';
    $('metric-coverage').textContent=live?'Model usage so far':money(run.total_usd)+' including VM';
    $('metric-latency').textContent=live?'Running':run.seconds.toFixed(2)+' s';
    $('portfolio-total').hidden=false;
    $('portfolio-total').textContent=live?'VM allocation finalizes when the run finishes.':
      'Model usage '+(fees.length===calls.length && calls.length?money(subtotal):'unavailable')+' · allocated VM '+money(run.vm_usd)+' · total '+money(run.total_usd);
    const result={case_id:'portfolio',status:run.status,answer:run.answer,verdict:live?null:{passed:run.passed}};
    overview.run(result);
    $('answer').replaceChildren(el('h3','Request'),el('p',run.prompt || ''),el('h3','Answer'),
      el('pre',run.answer || run.error || 'Awaiting final answer…'));
    $('rubric').textContent=live?'':run.passed?'Fixture checks passed':'Fixture checks failed';
  }
  function history(runs) {
    $('mini-run-count').textContent=runs.length+' four-model runs';
    $('mini-recent').textContent=runs.length?title(runs[0]):'Run a request to start a history.';
    $('runs').replaceChildren(...runs.slice(0,12).map(run=>{
      const button=el('button',title(run)+' · '+(run.passed?'Pass':'Fail')+' · '+money(run.total_usd));
      button.disabled=$('run').disabled;
      button.onclick=()=>{
        if(overview.active()==='history-panel')overview.close();
        $('portfolio-task').value=run.case;
        $('portfolio-variant').value=String(run.variant);
        $('policy').value=run.policy;
        startView(); draw(run,false);
      };
      return button;
    }));
  }
  async function load() {
    clearTimeout(timer);
    const token=++ticket;
    const result=await api('/api/portfolio');
    if(!opened || token!==ticket)return;
    running(result.active);
    history(result.runs);
    const run=result.current || result.runs[0];
    if(run)draw(run,result.active);
    status(result.active?'Routing request…':'Ready');
    if(result.active)timer=setTimeout(()=>load().catch(failed),400);
  }
  function failed(error) {
    if(opened){running(false);status(error.message);}
  }
  function enter() {
    opened=true;
    controls(false);
    startView();
    load().catch(failed);
  }
  async function submit() {
    const token=++ticket;
    clearTimeout(timer);
    startView();
    running(true);
    status('Routing request…');
    try {
      await api('/api/portfolio',{method:'POST',body:JSON.stringify({
        case:$('portfolio-task').value,variant:Number($('portfolio-variant').value),policy:$('policy').value})});
      if(opened && token===ticket)await load();
    } catch(error){if(token===ticket)failed(error);}
  }
  return {selected,controls,load,enter,leave,submit,open:()=>opened};
})();
