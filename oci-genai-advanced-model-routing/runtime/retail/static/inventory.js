'use strict';

(() => {
  const get = id => document.getElementById(id);
  const open = get('inventory-open');
  const submit = get('inventory-submit');
  const status = get('inventory-status');
  const results = get('inventory-results');
  const usd = n => Number.isFinite(n) ? '$' + n.toFixed(8) : 'Unknown';
  let generation = 0;
  let timer;

  function element(tag, text, cls) {
    const node = document.createElement(tag);
    node.textContent = text;
    if (cls) node.className = cls;
    return node;
  }
  function render(data) {
    results.replaceChildren();
    get('inventory-stock').textContent = '';
    submit.disabled = Boolean(data?.active);
    for (const id of ['inventory-location','inventory-mode']) get(id).disabled = submit.disabled;
    if (!data) {
      status.textContent = 'Ready';
      return;
    }
    const s = data.stock;
    get('inventory-stock').textContent = [s.location, s.sku, data.snapshot,
      s.on_hand_units + ' on hand − ' + s.committed_units + ' committed = ' +
      (s.on_hand_units - s.committed_units) + ' available'].join(' · ');
    status.textContent = data.active ? 'Live routes in progress' : 'Run finished';
    get('inventory-basis').textContent = 'Active VM compute at $' + data.vm_usd_hour +
      '/hour × model request time, including OCI wait time. Total includes inference and active compute.';
    for (const arm of data.routes) {
      const card = element('article','', 'inventory-arm');
      card.dataset.state = arm.status;
      const local = arm.model === 'Qwen3-1.7B';
      card.dataset.route = local ? 'local' : 'oci';
      card.append(element('h3',arm.model), element('div',arm.status,'inventory-state'));
      const path = element('ol','','inventory-path');
      path.setAttribute('aria-label','Model flight path');
      for (const label of ['get_inventory',local ? 'VM · llama.cpp' : 'LiteLLM · OCI GenAI','Stock update']) {
        path.append(element('li',label));
      }
      card.append(path);
      if (arm.status === 'completed') {
        card.append(element('p',arm.answer,'inventory-answer'),
          element('small',arm.correct ? 'Inventory facts match' : 'Review against stock record'));
      }
      if (arm.message) card.append(element('p',arm.message));
      if (Number.isFinite(arm.seconds)) {
        const stats = element('dl','','inventory-stats');
        for (const [label,value] of [['Latency',arm.seconds.toFixed(2)+' s'],['Inference',usd(arm.inference_usd)],
          ['VM compute',usd(arm.vm_usd)],['Total',usd(arm.total_usd)]]) {
          stats.append(element('dt',label),element('dd',value));
        }
        card.append(stats);
      }
      results.append(card);
    }
  }
  async function load(start=false) {
    clearTimeout(timer);
    const version = ++generation;
    submit.disabled = true;
    try {
      const options = start ? {method:'POST',body:JSON.stringify({
        location:get('inventory-location').value,route:get('inventory-mode').value})} : {};
      const {comparison} = await api('/api/inventory-summary',options);
      if (version !== generation) return;
      render(comparison);
      if (comparison?.active) timer=setTimeout(() => load(),400);
    } catch (e) {
      if (version !== generation) return;
      status.textContent=e.message;
      submit.disabled=false;
      get('inventory-location').disabled=get('inventory-mode').disabled=false;
    }
  }
  open.addEventListener('click',() => load());
  submit.addEventListener('click',() => load(true));
  get('widget-dialog').addEventListener('close',() => { ++generation; clearTimeout(timer); });
  get('signout').addEventListener('click',() => { ++generation; clearTimeout(timer); render(null); });
})();
