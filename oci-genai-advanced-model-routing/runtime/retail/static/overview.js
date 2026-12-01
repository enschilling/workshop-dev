'use strict';

const overview = (() => {
  const id = name => document.getElementById(name);
  const dialog = id('widget-dialog');
  const store = id('view-store');
  const body = id('widget-content');
  const titles = {
    flight:'Model flight path', 'cost-panel':'Cost by model call', 'policy-panel':'Policy economics',
    'trace-panel':'Live trace', 'answer-panel':'Recommendation & evidence',
    'history-panel':'Recent runs', 'environment-panel':'Environment', 'inventory-panel':'Inventory summary'
  };
  let opener;

  document.querySelectorAll('[data-view]').forEach(button => {
    button.addEventListener('click', () => {
      const panel = id(button.dataset.view);
      opener = button;
      id('widget-dialog-title').textContent = titles[panel.id];
      body.append(panel);
      dialog.showModal();
      body.scrollTop = 0;
    });
  });
  id('close-widget').onclick = () => dialog.close();
  dialog.addEventListener('close', () => {
    flight.stopReplay();
    if (body.firstElementChild) store.append(body.firstElementChild);
    opener?.focus({preventScroll:true});
  });

  function route(decisions, cursor) {
    const decision = decisions[cursor];
    id('mini-model').textContent = decision.event.selected_model.split('/').pop().replace(/^openai\./,'');
    id('mini-step').textContent = 'Decision ' + (cursor+1) + ' of ' + decisions.length + ' · ' + id('flight-transition').textContent;
    id('mini-route').replaceChildren(...decisions.map((d,i) => {
      const mark = document.createElement('i');
      mark.className = 'lane-' + d.lane + (i===cursor ? ' current' : '');
      return mark;
    }));
  }

  function cost(points) {
    const chart = id('mini-cost');
    chart.replaceChildren();
    const total = points.at(-1)?.sum || 0;
    if (!points.length) return;
    let d='', previous=0;
    for (const [i,p] of points.entries()) {
      const y = 27 - 24*p.sum/(total || 1);
      if (Number.isFinite(p.cost)) d += 'M '+(2+245*i/points.length)+' '+(27-24*previous/(total||1))+' H '+(2+245*(i+1)/points.length)+' V '+y+' ';
      previous=p.sum;
    }
    const path=document.createElementNS('http://www.w3.org/2000/svg','path');
    path.setAttribute('d',d);
    chart.append(path);
  }

  function policies(data) {
    const names = {baseline:'Fixed',trained:'Trained',switchyard:'Switchyard'};
    id('mini-policies').replaceChildren(...data.policies.map(p => {
      const line = document.createElement('span');
      const label = document.createElement('span');
      const value = document.createElement('b');
      label.textContent = names[p.policy];
      value.textContent = Number.isFinite(p.projected_monthly_model_usd)
        ? '$'+p.projected_monthly_model_usd.toLocaleString('en-US',{minimumFractionDigits:2,maximumFractionDigits:5})
        : 'Unavailable';
      line.append(label,value);
      return line;
    }));
    id('mini-volume').textContent = data.case_id + ' · ' + data.monthly_tasks_assumed.toLocaleString() + ' tasks/month';
  }

  function event(e,count) {
    id('mini-events').textContent = count + (count===1 ? ' event' : ' events');
    id('mini-last').textContent = labels[e.type] || e.type;
  }

  function run(r) {
    const verdict = r.verdict?.passed;
    id('mini-quality').textContent = verdict === true ? 'Critical checks passed · review prose'
      : verdict === false ? 'Critical checks failed' : r.answer ? 'Human review required' : 'Review recommendation and checks';
    id('mini-answer').textContent = r.answer ? 'Answer available' : r.status==='failed' ? 'Run failed' : r.status==='cancelled' ? 'Run cancelled' : 'Awaiting an answer';
    let summary = r.answer || '';
    try {
      const plan = JSON.parse(summary.replace(/^```json\s*|```$/g,''));
      if (r.case_id !== 'custom' && plan.transfer_units !== undefined) {
        id('mini-answer').textContent = plan.transfer_units + ' units from ' + plan.source;
        summary = '$' + plan.freight_usd + ' freight · arrival day ' + plan.arrival_start_day;
      }
    } catch { /* Free-text recommendations use the first lines as a preview. */ }
    id('mini-recommendation').textContent = summary;
  }

  function history(runs) {
    id('mini-run-count').textContent = runs.length + (runs.length===1 ? ' saved run' : ' saved runs');
    const last = runs[0];
    id('mini-recent').textContent = last ? 'Latest: '+last.case_id+' · '+last.policy : 'Run a scenario to start a history.';
  }

  function clearRun() {
    id('mini-events').textContent='0 events';
    id('mini-last').textContent='Awaiting a request';
    id('mini-model').textContent='Awaiting a decision';
    id('mini-step').textContent='Routing decisions and tool results';
    id('mini-route').replaceChildren();
    id('mini-answer').textContent='Awaiting an answer';
    id('mini-quality').textContent='Review recommendation and checks';
    id('mini-recommendation').textContent='';
    id('current-run').textContent='Select a scenario or open a recent run.';
    id('metric-cost').textContent='—';
    id('metric-calls').textContent='0';
    id('metric-coverage').textContent='Model cost · this run';
    id('metric-latency').textContent='—';
  }

  return {route,cost,policies,event,run,history,clearRun,
    active:()=>dialog.open ? body.firstElementChild?.id : null, close:()=>dialog.close()};
})();
