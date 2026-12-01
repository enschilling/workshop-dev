"use strict";
const $ = id => document.getElementById(id);
const cards = [
  ["qwen3-1.7b","Qwen3-1.7B","Local stock formatter"],
  ["google.gemini-2.5-flash-lite","Gemini 2.5 Flash-Lite","Supplier language"],
  ["openai.gpt-oss-20b","GPT-OSS-20B","Structured extraction"],
  ["openai.gpt-oss-120b","GPT-OSS-120B","Constrained planning"]
];
const names = Object.fromEntries(cards.map(([id,name])=>[id,name]));
const label = id => names[(id || "").split("/").pop()] || "Unavailable";
const money = value => value == null ? "Unavailable" : "$"+value.toFixed(6);
function node(tag,text){const n=document.createElement(tag);n.textContent=text;return n;}
function card(title,detail){const n=node("article","");n.append(node("strong",title),node("small",detail));return n;}
for(const [,name,role] of cards) $("pool").append(card(name,role));
async function refresh(){
  const response=await fetch("/api/portfolio");
  if(response.status===401){$("submit").disabled=true;$("status").textContent="Sign in through the routing control room, then open Four-model routing.";return;}
  if(!response.ok) throw Error("Unable to load portfolio results.");
  const {active,runs}=await response.json();
  $("submit").disabled=active;
  $("status").textContent=active?"Routing request…":runs.length?"Ready":"Ready for the first request.";
  if(active) setTimeout(()=>refresh().catch(showError),1000);
  if(!runs.length) return;
  const run=runs[0];$("latest").hidden=false;$("reason").textContent=run.reason || run.error || "";
  Array.from($("pool").children).forEach((n,i)=>n.classList.toggle("selected",label(run.selected)===cards[i][1]));
  $("path").replaceChildren(...run.calls.map(c=>card((c.kind==="judge"?"Classifier · ":"Answer · ")+label(c.model),
    c.status+" · "+c.seconds.toFixed(2)+" s · "+money(c.model_usd)+" model usage")));
  $("outcome").textContent=(run.passed?"Fixture checks passed":"Fixture checks failed")+" · "+run.seconds.toFixed(2)+" s · "+money(run.vm_usd)+" VM · "+money(run.total_usd)+" total";
  $("answer").textContent=run.prompt+"\n\n"+(run.answer||run.error||"");
  $("history").replaceChildren(...runs.slice(0,12).map(r=>{const row=node("tr","");for(const t of [r.case+" "+(["A","B","C"][r.variant]),r.policy,label(r.selected),r.passed?"Pass":"Fail",r.seconds.toFixed(2)+" s",money(r.total_usd)])row.append(node("td",t));return row;}));
}
function showError(e){$("status").textContent=e.message;}
$("controls").onsubmit=async e=>{e.preventDefault();$("submit").disabled=true;try{
  const response=await fetch("/api/portfolio",{method:"POST",headers:{"Content-Type":"application/json","X-Retail-Request":"1"},
    body:JSON.stringify({case:$("case").value,variant:Number($("variant").value),policy:$("policy").value})});
  if(!response.ok)throw Error((await response.json()).detail || "Run failed");
  await refresh();
}catch(err){$("submit").disabled=false;showError(err);}};
refresh().catch(showError);
