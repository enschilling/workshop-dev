# Scenario and Contract Assets

All scenario records are fictional. They define reproducible expected behavior, not a production inventory model. No model credentials, deployment endpoints or application images are included.

- `scenario/scenario.json`: interval conventions, shipment, scope template and assumptions.
- `scenario/inventory.csv`: start-of-day-0 stock and commitments.
- `scenario/demand.csv`: constant units/day for the frozen interval.
- `scenario/shipment.json`: delayed inbound shipment.
- `scenario/bridge-options.csv`: approved alternatives and freight.
- `scenario/supplier-policy.md`: ingestible policy with source ID/version and conditions.
- `scenario/evaluation-cases.json`: prompts and human-checkable rubrics.
- `scenario/routing-business-cases.json`: required LiteLLM/Switchyard matched-workload and recovery verification contracts.
- `scenario/cost-example.json`: explicitly synthetic arithmetic records, not provider measurements.
- `contracts/event.schema.json`: proposed dashboard event shape.

The runtime implementer must build schema/ingestion jobs, retrieval embeddings/indexes, authorization overlays and source-ID citations from these assets. Shared fixture content can be seeded into participant-isolated views, but a public CSV itself does not enforce access. The core path is read-only and never places an order or executes a transfer.
