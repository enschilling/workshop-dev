'use strict';

const flight = (() => {
  const element = id => document.getElementById('flight-' + id);
  const panel = document.getElementById('flight');
  const rail = element('steps');
  const replay = element('replay');
  const decisions = [];
  const models = [];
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
    const evidence = event.evidence || {};
    const details = [event.engine];
    const previous = decisions[index - 1];
    element('transition').textContent = !previous ? 'Initial model selection'
      : previous.event.selected_model === event.selected_model ? 'Model retained'
      : 'Model switch from ' + shortModel(previous.event.selected_model);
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
    decisions.length = models.length = 0;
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
    element('first').textContent = 'First model';
    element('second').textContent = 'Second model';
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
    if (!models.includes(model)) models.push(model);
    const lane = models.indexOf(model);
    element(lane === 0 ? 'first' : 'second').textContent = shortModel(model);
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

  return {reset, observe, complete, stopReplay, describe(text) { element('case').textContent = text; }};
})();
