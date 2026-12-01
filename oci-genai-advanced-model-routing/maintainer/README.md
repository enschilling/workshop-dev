# Maintainer materials

This area supports workshop authors, instructors and deployment operators. It is intentionally absent from the attendee navigation. The attendee path is the introduction, six labs and learner worksheet.

- [Preparation and answer key](facilitator/preparation.md)
- [Authoring status and remaining work](AUTHORING.md)
- [Resume checkpoint](SESSION_CHECKPOINT.md)
- [Runtime execution evidence](validation/RUNTIME.md)
- [Four-model routing pilot](validation/four-model-pilot.md)
- [SH-204 model-pair pilot](validation/model-pair-pilot.md)
- [Validation summary](validation/REPORT.md)
- [Architecture](reference/architecture.md)
- [Application contract](reference/application-contract.md)
- [Business-value experiments](reference/business-value.md)
- [Cost methodology](reference/cost-methodology.md)
- [Deployment alternatives](reference/deployment-options.md)
- [Troubleshooting reference](reference/troubleshooting.md)
- [Sources](reference/sources.md)

From the workshop root, run `python maintainer/validation/check_workshop.py`. The checker validates navigation boundaries, event-neutral learner wording, local links, lab structure, schedule and scenario arithmetic. Runtime source and deployment artifacts remain under `runtime/`.

Keep account-specific access files, endpoints, cloud IDs, passwords and signing keys outside this repository. GitHub Pages is documentation hosting, not an access-control boundary; this folder separates audiences without claiming confidentiality.
