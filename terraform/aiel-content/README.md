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
