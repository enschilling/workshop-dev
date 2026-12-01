'use strict';

const economics = (() => {
  const byId = id => document.getElementById(id);
  const usd = value => Number.isFinite(value)
    ? '$' + value.toLocaleString('en-US', {minimumFractionDigits: 2, maximumFractionDigits: 8})
    : 'Unavailable';
  const attempts = new Map();
  const outcomes = new Map();
  const tools = [
    ['get_shipment','Shipment','▱'], ['get_inventory','Inventory','▦'],
    ['get_demand','Demand','∿'], ['search_policy','Policy','§'],
    ['evaluate_bridge_options','Bridge options','◇']
  ];
  const reads = [];
  const policyNames = {baseline: 'Fixed baseline', trained: 'Trained routing', switchyard: 'Switchyard'};
  let selected = -1;
  let latest = -1;
  let terminal = false;
  let selectDecision;

  function tag(name, text, cls) {
    const node = document.createElement(name);
    if (text !== undefined) node.textContent = text;
    if (cls) node.className = cls;
    return node;
  }

  function svg(name, attrs) {
    const node = document.createElementNS('http://www.w3.org/2000/svg', name);
    for (const [key, value] of Object.entries(attrs)) node.setAttribute(key, value);
    return node;
  }

  function outcome(e) {
    if (e.type === 'retrieval_completed') {
      const sources = [...new Set((e.chunks || []).map(c => c.source_id).filter(Boolean))];
      return ['Source retrieved', sources.join(', ') || e.backend];
    }
    if (e.type === 'tool_completed') {
      if (!e.ok) return ['Read failed', e.tool, 'error'];
      const result = e.result || {};
      if (Array.isArray(result.rows)) return [e.tool, result.rows.length + ' records read'];
      if (result.best_option) return [e.tool, result.best_option.units + ' units from ' + result.best_option.source];
      if (Array.isArray(result.chunks)) return [e.tool, result.chunks.length + ' passages'];
      return [e.tool, 'Read succeeded'];
    }
    if (e.type === 'evidence_gate_requested') return ['Evidence requested', (e.missing_tools || []).join(', ')];
    if (e.type === 'model_failed') return ['Model call failed', e.error_type || 'Inspect trace', 'error'];
    if (e.type === 'run_completed') return ['Answer returned', e.verdict?.passed === true ? 'Critical checks passed' : e.verdict?.passed === false ? 'Critical checks failed' : 'Human review required'];
    if (e.type === 'run_cancelled' || e.type === 'run_failed') return ['Run ended', e.type.slice(4), 'error'];
  }

  function observe(e, decision) {
    if (e.type === 'tool_completed' && decision >= 0) reads.push({tool:e.tool, ok:e.ok, decision});
    const item = outcome(e);
    if (item && decision >= 0) {
      if (!outcomes.has(decision)) outcomes.set(decision, []);
      outcomes.get(decision).push(item);
    }
    const key = e.type === 'usage_finalized' ? e.id : e.attempt_id;
    const tracksCall = ['model_started','usage_finalized','model_failed','model_completed'].includes(e.type);
    if (tracksCall && key) {
      const call = attempts.get(key) || {decision, model: e.model, status: 'pending'};
      if (e.type === 'usage_finalized') Object.assign(call, e);
      if (e.type === 'model_failed') call.status = 'failed';
      if (e.type === 'model_completed') call.status = 'completed';
      attempts.set(key, call);
    }
    if (['run_cancelled','run_failed','run_completed'].includes(e.type)) terminal = true;
    if (item || tracksCall || terminal) render();
  }

  // Each station shows the evidence available through the inspected decision.
  function drawTools() {
    const section = byId('tool-map');
    section.hidden = !reads.length;
    if (!reads.length) return;
    const row = byId('tool-stations');
    const soFar = reads.filter(r => r.decision <= selected);
    byId('tool-count').textContent = new Set(soFar.filter(r=>r.ok).map(r=>r.tool)).size + ' / ' + tools.length + ' sources read';
    tools.forEach(([name, label, symbol], i) => {
      const history = soFar.filter(r => r.tool === name);
      const last = history.at(-1);
      const state = !last ? 'Awaiting read' : !last.ok ? 'Read failed' : history.some(r => !r.ok) ? 'Recovered' : 'Read';
      let button = row.children[i];
      if (!button) {
        button = tag('button');
        button.type = 'button';
        const icon = tag('i', symbol);
        icon.setAttribute('aria-hidden','true');
        button.append(icon, tag('strong', label), tag('small'));
        row.append(button);
      }
      button.children[2].textContent = state;
      button.disabled = !last;
      button.dataset.state = !last ? 'waiting' : last.ok ? 'ok' : 'error';
      button.setAttribute('aria-label', label + ', ' + state + (last ? ', go to decision ' + (last.decision+1) : ''));
      button.onclick = () => { if (last) selectDecision(last.decision); };
    });
  }

  function draw(points, shown) {
    const chart = byId('spend-chart');
    chart.replaceChildren();
    const ceiling = points.at(-1)?.sum || 0;
    const left = 91, right = 680, top = 17, bottom = 108;
    const x = i => left + (right - left) * i / Math.max(1, points.length);
    const y = sum => bottom - (bottom - top) * sum / (ceiling || 1);
    for (const frac of [0, .5, 1]) {
      const level = bottom - (bottom - top) * frac;
      chart.append(svg('line', {x1:left,x2:right,y1:level,y2:level,class:'cost-grid'}));
      const label = svg('text', {x:left - 9,y:level + 4,'text-anchor':'end',class:'cost-axis'});
      label.textContent = frac && !ceiling ? '' : usd(ceiling * frac);
      chart.append(label);
    }
    let prev = 0;
    shown.forEach((p, i) => {
      const next = i + 1;
      if (Number.isFinite(p.cost)) {
        chart.append(svg('path', {d:'M '+x(i)+' '+y(prev)+' H '+x(next)+' V '+y(p.sum),class:'cost-line'}));
        chart.append(svg('circle', {cx:x(next),cy:y(p.sum),r:next === shown.length ? 5 : 3.5,class:'cost-point'}));
      } else {
        chart.append(svg('path',{d:'M '+(x(next)-4)+' 116 l4 -4 4 4 -4 4 Z',class:'cost-missing'}));
      }
      const tick = svg('text',{x:x(next),y:136,'text-anchor':'middle',class:'cost-axis'});
      tick.textContent = next;
      chart.append(tick);
      prev = p.sum;
    });
  }

  function render() {
    let sum = 0;
    const points = Array.from(attempts.values(), call => {
      if (Number.isFinite(call.cost)) sum += call.cost;
      return {...call, sum};
    });
    const shown = points.filter(p => p.decision <= selected);
    const last = shown.at(-1);
    const known = shown.filter(p => Number.isFinite(p.cost)).length;
    const finished = terminal && selected === latest && shown.length > 0 && shown.every(p => p.status === 'completed' && Number.isFinite(p.cost));
    byId('spend-title').textContent = finished ? 'Run model cost' : 'Known subtotal';
    byId('spend-sum').textContent = known ? usd(last.sum) : '—';
    byId('spend-coverage').textContent = shown.length
      ? known + ' of ' + shown.length + ' calls priced through this step'
      : 'Waiting for a model attempt';
    draw(points, shown);
    overview.cost(points);
    drawTools();

    const current = shown.filter(p => p.decision === selected);
    const detail = byId('call-detail');
    detail.replaceChildren();
    for (const call of current) {
      const charge = Number.isFinite(call.cost) ? '+' + usd(call.cost) : call.status === 'pending' && !terminal ? 'Usage pending' : 'Cost unknown';
      const text = [charge, call.model];
      if (Number.isFinite(call.input_tokens) && Number.isFinite(call.output_tokens)) text.push(call.input_tokens + ' in / ' + call.output_tokens + ' out');
      if (Number.isFinite(call.elapsed_ms)) text.push((call.elapsed_ms / 1000).toFixed(2) + ' s');
      detail.append(tag('p', text.filter(Boolean).join(' · ')));
    }

    const list = byId('decision-outcomes');
    list.replaceChildren();
    const entries = outcomes.get(selected) || [];
    for (const [label, value, type] of entries) {
      const chip = tag('li', undefined, type);
      chip.append(tag('strong', label), tag('span', value));
      list.append(chip);
    }
    if (!entries.length) list.append(tag('li', selected < 0 ? 'Select a run to see tool results.' : 'No subsequent tool or task outcome recorded for this decision.'));
    // Keep existing buttons so incoming usage events do not displace keyboard focus.
    const rail = byId('cost-steps');
    for (const [i, p] of points.entries()) {
      let button = rail.children[i];
      if (!button) {
        button = tag('button', String(i + 1));
        button.type = 'button';
        button.onclick = () => selectDecision(p.decision);
        rail.append(button);
      }
      button.disabled = p.decision < 0;
      button.setAttribute('aria-pressed', String(p.decision === selected));
      button.setAttribute('aria-label', 'Call ' + (i + 1) + ', ' + (p.model || 'model') + ', ' + usd(p.cost));
    }
  }

  function compare(data) {
    const drivers = data.policies.map(policy => {
      const row = tag('tr');
      const calls = Object.entries(policy.model_calls).map(([model, count]) =>
        count + ' × ' + model.split('/').pop().replace(/^openai\./, '')).join(', ');
      for (const value of [policyNames[policy.policy], calls || '—', policy.input_tokens?.toLocaleString() ?? '—', policy.output_tokens?.toLocaleString() ?? '—'])
        row.append(tag('td', value));
      return row;
    });
    byId('cost-drivers').replaceChildren(...drivers);
    const board = byId('policy-board');
    const maximum = Math.max(0,...data.policies.map(p => p.projected_monthly_model_usd || 0));
    const cards = data.policies.map(p => {
      const card = tag('article', undefined, 'policy-card ' + p.policy);
      const projected = p.projected_monthly_model_usd;
      card.append(tag('h3', policyNames[p.policy]), tag('span', 'Projected model cost / month'), tag('strong', usd(projected)));
      const bar = svg('svg', {viewBox:'0 0 100 4',preserveAspectRatio:'none','aria-hidden':'true',class:'policy-bar'});
      bar.append(svg('rect',{width:100,height:4,rx:2,class:'bar-base'}));
      if (Number.isFinite(projected) && maximum) bar.append(svg('rect',{width:100*projected/maximum,height:4,rx:2,class:'bar-value'}));
      card.append(bar, tag('p','Measured total ' + usd(p.total_model_cost_usd) + ' · ' + p.runs + (p.runs === 1 ? ' run' : ' runs')));
      const delta = p.projected_monthly_difference_usd;
      let change = 'Savings unavailable';
      if (p.policy === 'baseline') change = 'Baseline reference';
      else if (p.matched_configuration && Number.isFinite(delta)) {
        change = delta === 0 ? 'Same monthly cost' : usd(Math.abs(delta)) + (delta > 0 ? ' saved / month' : ' more / month');
      }
      card.append(tag('b', change, p.policy === 'baseline' || !p.matched_configuration ? '' : delta < 0 ? 'increase' : 'saving'));
      if (p.runs) card.append(tag('small', ['routine','spanish'].includes(data.case_id) ? 'Human quality review required' : p.successes + ' / ' + p.runs + ' critical checks passed by run'));
      return card;
    });
    board.replaceChildren(...cards);
    byId('policy-volume').textContent = data.monthly_tasks_assumed.toLocaleString() + ' tasks / month · ' + (data.evidence_origin === 'synthetic' ? 'synthetic sample' : 'measured sample');
  }

  return {
    observe, compare,
    select(index, last) { selected = index; latest = last; render(); },
    bind(callback) { selectDecision = callback; },
    reset() {
      attempts.clear(); outcomes.clear(); reads.length = 0; terminal = false; selected = latest = -1;
      byId('cost-steps').replaceChildren(); render();
    }
  };
})();
