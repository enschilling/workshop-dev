# AI Experience Live infrastructure

Use this directory as the source for the separate infrastructure repository. Keep the package names and archive contents intact. Do not upload the entire directory to Resource Manager.

| Track | Purpose | Sources | Resource Manager upload |
| --- | --- | --- | --- |
| Foundation | One reservation | [Attendee](foundation/attendee/) | [Attendee stack](foundation/AIEL-Foundation-attendee-1.0.0.zip) and [input contract](foundation/attendee-manifest.json) |
| Foundation | Workshop 1 private snapshot | [Builder](foundation/workshop1/) | Generate a private ZIP per reservation |
| Advanced | One reservation | [Attendee](advanced/attendee/) | [Attendee stack](advanced/asterion-attendee-orm.zip) |
| Advanced | Optional personal deployment | [Personal](advanced/personal/) | [Personal stack](advanced/asterion-orm.zip) |
| Advanced | Shared resources | [Shared](advanced/shared/) | [Shared foundation](advanced/asterion-foundation.zip) |

Use the shared stack only for separately authorized shared infrastructure. Never substitute the personal stack for an attendee stack. Only the personal upload is intended for the optional take-home exercise.

For Foundation Workshop 1, install the dependencies in `foundation/workshop1/operator-requirements.txt` in an isolated Python environment. Run `python make_snapshot.py NAMESPACE BUCKET OUTPUT` from that directory. Choose a new private output path outside Git and retain that exact archive in the reservation’s private workspace.

Source files sit at the root of each corresponding upload. Preserve hidden lock files, permissions and the original bytes. Retain the tested release files under `assets/`. Exclude provider caches, state, private variables, generated seat archives, wallets and credentials.

### Foundation event data

The attendee stack provisions the database and Workbench. The [Workshop 1 builder](foundation/workshop1/make_snapshot.py) packages the per-reservation Iceberg snapshot separately. Its source is the [Asterion Racing event CSV](https://github.com/ley-sylvester/livestack/blob/5c57f5e50b8950a1929942643a9d5f631ce19452/ailakehouse-racing/_deploy/ll-asterion-racing/ingestion/demodata/bronze/fuel_pump_telemetry.csv) at revision `5c57f5e`. Keep the [local copy](foundation/workshop1/fuel_pump_telemetry.csv) byte-identical. Follow the [operator procedure](../../facilitator/aiel-content/foundation/setup/OPERATOR.md) for a fresh seat. The CSV digest is checked by the builder, Terraform and setup. The installer verifies all measurements against the source through both database identities. When adopting a new approved revision, update those checks together and repeat the handoff tests.
