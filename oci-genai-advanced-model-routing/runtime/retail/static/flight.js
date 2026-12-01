'use strict';

const flight = (() => {
  const element = id => document.getElementById('flight-' + id);
  const panel = document.getElementById('flight');
  const rail = element('steps');
  const replay = element('replay');
  const decisions = [];
  const fleet = [
    {id:'qwen3-1.7b', name:'Qwen3-1.7B', color:'#a4e6a5', radius:11},
    {id:'gemini-2.5-flash-lite', name:'Gemini 2.5 Flash-Lite', color:'#c0a4ff', radius:14},
    {id:'gpt-oss-20b', name:'GPT-OSS-20B', color:'#85e5f1', radius:17},
    {id:'gpt-oss-120b', name:'GPT-OSS-120B', color:'#ffb394', radius:20}
  ];
  let nodes = [];
  function key(model) {
    return model.split('/').pop().replace(/^(openai|google)\./i, '').toLowerCase();
  }
  function svg(tag, attrs) {
    const node = document.createElementNS('http://www.w3.org/2000/svg', tag);
    for (const [name, value] of Object.entries(attrs)) node.setAttribute(name, value);
    return node;
  }
  function map(portfolioEnabled, policy = '', candidates = []) {
    const models = portfolioEnabled ? fleet : fleet.slice(2);
    const allowed = new Set(candidates.map(key));
    for (const id of ['tracks','planets','labels']) element(id).replaceChildren();
    nodes = models.map((model, index) => {
      const y = (index + 0.5) * 290 / models.length;
      const path = 'M323 132 C415 132 435 '+y+' 523 '+y;
      const track = svg('g', {class:'orbit'});
      for (const cls of ['halo','track','packet']) track.append(svg('path',{d:path,class:cls,pathLength:100}));
      const planet = svg('g', {class:'destination',transform:'translate(523 '+y+')'});
      planet.append(svg('circle',{r:model.radius,fill:model.color}),
        svg('circle',{r:model.radius,fill:'url(#sphere-shade)'}),
        svg('ellipse',{rx:model.radius*1.55,ry:model.radius*.39,transform:'rotate(-20)',fill:'none',stroke:'currentColor'}),
        svg('circle',{r:model.radius+7,class:'selection-ring',fill:'none',stroke:'currentColor','stroke-dasharray':'2 4'}));
      const label = document.createElement('span');
      label.className = 'sky-model';
      label.style.top = (y/290*100)+'%';
      const name = document.createElement('strong');
      name.textContent = model.name;
      const status = document.createElement('small');
      const scope = policy === 'fixed' ? (index === models.length-1 ? 'Fixed target' : 'Outside policy')
        : policy ? (allowed.has(model.id) ? 'Available' : 'Outside policy')
        : fleet.indexOf(model) >= 2 ? 'Guided model' : 'Four-model exercise';
      status.textContent = scope;
      label.append(name, status);
      for (const node of [track,planet,label]) {
        node.style.color = model.color;
        node.classList.toggle('outside', ['Outside policy','Four-model exercise'].includes(scope));
      }
      element('tracks').append(track);
      element('planets').append(planet);
      element('labels').append(label);
      return {model,track,planet,label,status,scope};
    });
    element('scope').textContent = policy ? 'The illuminated path follows the recorded call.'
      : portfolioEnabled ? 'Guided scenarios use the GPT-OSS pair. Choose Lab 4 · Four-model routing to route across the fleet.' : 'Guided scenarios use the GPT-OSS pair.';
  }
  let context = [];
  let cursor = -1;
  let timer = null;
  let terminal = false;
  let follow = true;

  function stopReplay() {
    clearInterval(timer);
    timer = null;
    replay.textContent = 'Replay path';
    document.getElementById('cost-replay').textContent = 'Replay costs';
  }

  function shortModel(model) {
    return model.replace(/^(oci\/openai\.|openai\/|oci\/)/i, '');
  }

  function display(index) {
    const decision = decisions[index];
    if (!decision) return;
    cursor = index;
    const {event, lane, history} = decision;
    panel.dataset.lane = String(lane);
    for (const [i, node] of nodes.entries()) {
      for (const item of [node.track,node.planet,node.label]) item.classList.toggle('lit', i === lane);
      node.status.textContent = i === lane ? (event.call_role || 'Selected') : node.scope;
    }
    const evidence = event.evidence || {};
    const details = [event.engine];
    const previous = decisions[index - 1];
    element('transition').textContent = event.call_role || (!previous ? 'Initial model selection'
      : previous.event.selected_model === event.selected_model ? 'Model retained'
      : 'Model switch from ' + shortModel(previous.event.selected_model));
    if (history.length) details.push(history.join(', '));
    if (Number.isFinite(evidence.confidence) && Number.isFinite(evidence.threshold)) {
      details.push('Confidence ' + evidence.confidence.toFixed(3) + ' / threshold ' + evidence.threshold);
    } else if (evidence.source) {
      details.push('Evidence: ' + evidence.source);
    }
    if (event.probabilities) {
      for (const [tier, probability] of Object.entries(event.probabilities)) {
        if (Number.isFinite(probability)) details.push(tier + ' score ' + probability.toFixed(3));
      }
      if (Number.isFinite(event.bar)) details.push('Selection threshold ' + event.bar);
    }
    element('detail').textContent = details.filter(Boolean).join(' · ');
    element('model').textContent = event.selected_model;
    element('counter').textContent = 'Decision ' + (index + 1) + ' of ' + decisions.length;
    economics.select(index, decisions.length - 1);
    overview.route(decisions, index);
    for (const [i, button] of Array.from(rail.children).entries()) {
      button.setAttribute('aria-pressed', String(i === index));
    }
    panel.classList.remove('pulse');
    // Restart the finite light pulse even for consecutive selections of the same model.
    void panel.offsetWidth;
    panel.classList.add('pulse');
  }

  function reset() {
    stopReplay();
    decisions.length = 0;
    map(Boolean(environment?.four_model_portfolio));
    cursor = -1;
    terminal = false;
    follow = true;
    context = [];
    rail.replaceChildren();
    delete panel.dataset.lane;
    panel.classList.remove('pulse');
    replay.disabled = true;
    document.getElementById('cost-replay').disabled = true;
    element('transition').textContent = '';
    economics.reset();
    element('case').textContent = 'Select a run to explore its routing decisions.';
    element('counter').textContent = 'Awaiting selection';
    element('model').textContent = 'No decision recorded';
    element('detail').textContent = 'A route lights up when the policy selects a model.';
  }

  function complete() {
    terminal = true;
    replay.disabled = !decisions.length;
    document.getElementById('cost-replay').disabled = replay.disabled;
    if (!decisions.length) element('counter').textContent = '0 routing decisions';
  }

  function observe(event) {
    if (event.type !== 'routing_decided') economics.observe(event, decisions.length - 1);
    if (event.type === 'tool_completed') context.push(event.tool + (event.ok ? ' succeeded' : ' returned an error'));
    if (event.type === 'evidence_gate_requested') context.push('Missing evidence: ' + (event.missing_tools || []).join(', '));
    if (event.type === 'fallback_started') context.push('Fallback to ' + event.to_group);
    if (['run_completed', 'run_cancelled', 'run_failed'].includes(event.type)) complete();
    if (event.type !== 'routing_decided' || !event.selected_model) return;
    const model = event.selected_model;
    const lane = nodes.findIndex(node => node.model.id === key(model));
    const index = decisions.length;
    decisions.push({event, lane, history: context});
    context = [];
    const button = document.createElement('button');
    button.type = 'button';
    button.textContent = index + 1;
    button.setAttribute('aria-label', 'Decision ' + (index + 1) + ', ' + model);
    button.onclick = () => pick(index);
    rail.append(button);
    if (terminal) replay.disabled = false;
    if (follow) display(index);
    else {
      button.setAttribute('aria-pressed', 'false');
      element('counter').textContent = 'Decision ' + (cursor + 1) + ' of ' + decisions.length;
      economics.select(cursor, decisions.length - 1);
    }
  }

  function pick(index) {
    if (!decisions[index]) return;
    stopReplay();
    follow = index === decisions.length - 1;
    display(index);
  }

  replay.onclick = () => {
    if (timer !== null) return stopReplay();
    follow = false;
    display(0);
    if (decisions.length < 2) return;
    replay.textContent = 'Pause replay';
    document.getElementById('cost-replay').textContent = 'Pause replay';
    timer = setInterval(() => {
      display(cursor + 1);
      if (cursor === decisions.length - 1) stopReplay();
    }, 2000);
  };
  document.getElementById('cost-replay').onclick = () => replay.click();
  economics.bind(pick);

  return {map, reset, observe, complete, stopReplay, describe(text) { element('case').textContent = text; }};
})();
