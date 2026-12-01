"""Real LiteLLM routing plugins; Switchyard owns its stage decision."""
import contextvars, json
from pathlib import Path
from litellm.integrations.custom_logger import CustomLogger
from switchyard.libsy import algorithms, Step
from switchyard_litellm.plugins.switchyard_routing_plugin import _request

CURRENT=contextvars.ContextVar('retail_route',default=None)

async def stage_decision(messages, candidates, threshold):
    capable, efficient = candidates
    request=_request(messages)
    # Preserve explicit execution errors across the OpenAI -> Switchyard IR boundary.
    for original,converted in zip(messages,request['messages']):
        if original.get('role')=='tool':
            try: failed=bool(json.loads(original.get('content','{}')).get('error'))
            except (ValueError,AttributeError): failed=False
            if failed:converted['content'][0]['is_error']=True
    algo=algorithms.stage_router(picker='efficient_first',confidence_threshold=threshold,recent_window=8,
        tool_semantics={'observe':['get_inventory','get_shipment','get_demand','search_policy'],'plan':['evaluate_bridge_options']})
    decision=None
    async for step in algo.run_stream(request,{'any':candidates,'capable':[capable],'efficient':[efficient]}):
        if isinstance(step,Step.Done):
            outcome=step.outcome
            if outcome.response is not None:raise ValueError('Unexpected inference from decision-only stage policy')
            selected=outcome.selected_model_ids[0]
            decision={'engine':'NVIDIA NeMo Switchyard','selected_model':selected,
                'threshold':threshold,'algorithm':outcome.metadata.algorithm if outcome.metadata else 'stage_router',
                'evidence':outcome.metadata.evidence if outcome.metadata else None,
                'reason':'Actual stage-router outcome; inspect evidence for signals/defaults.'}
        else:raise ValueError('Decision-only Switchyard path cannot execute intermediate model calls')
    if decision is None:raise ValueError('No Switchyard outcome')
    return decision


class Policy(CustomLogger):
    def __init__(self,kind,artifact=None):
        super().__init__();self.kind=kind;self.artifact=artifact
        if kind=='trained':
            import joblib
            self.model=joblib.load(artifact)
    async def run(self,context):
        candidates=list(dict.fromkeys(context.candidate_models))
        if len(candidates)!=2:raise ValueError('Common-pool routing requires exactly two ordered candidates')
        capable,efficient=candidates
        if self.kind=='switchyard':
            state = CURRENT.get() or {}
            decision = await stage_decision(context.structured_messages, candidates, state.get('threshold', 0.30))
            selected = decision['selected_model']
        else:
            text='\n'.join(m.get('content','') for m in context.structured_messages if m.get('role')=='user' and isinstance(m.get('content'),str))[-12000:]
            x=self.model['vectorizer'].transform([text])
            probabilities={k:float(v.predict_proba(x)[0,1]) for k,v in self.model['heads'].items()}
            tier='efficient' if probabilities['efficient']>=.75 else 'capable' if probabilities['capable']>=.75 else max(probabilities,key=probabilities.get)
            selected=efficient if tier=='efficient' else capable
            decision={'engine':'outcome-label logistic classifier','selected_model':selected,'probabilities':probabilities,'bar':.75,
                'reason':'Cheapest eligible historical-label head over bar, otherwise highest prediction.',
                'limitation':'Historical source-model outcomes; current retail/model-pair calibration not established.'}
        if selected not in candidates:raise ValueError('Policy selected an unauthorized candidate')
        context.candidate_models=[selected]
        context.signals['retail_decision']=decision
        state=CURRENT.get()
        if state:
            state['decision']=decision
            state['store'].event(state['run'],'routing_decided',{'policy':self.kind,**decision},state['origin'])
        return context
