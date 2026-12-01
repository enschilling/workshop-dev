# Keep Shelves Stocked: Build an Intelligent Retail Supply Chain Assistant

Build and evaluate a retail assistant with OCI Generative AI, LiteLLM and NVIDIA NeMo Switchyard. Use supplier policy, stock and demand to resolve a delayed shipment, then compare model choices, answer quality and cost.

**Duration:** 90 minutes. **Audience:** developers and solution architects. **Environment:** an individual LiveLabs reservation with a prepared OCI VM and fictional retail data.

- [Start the workshop](workshops/sandbox/index.html)
- [Open the learner worksheet](worksheet/worksheet.md)

| Lab | Activity | Minutes |
| --- | --- | ---: |
| Introduction | Meet Harbor Retail and the shipment challenge | 5 |
| 1 | Inspect your prepared environment | 10 |
| 2 | Verify the deployment and OCI inference | 15 |
| 3 | Ground a recommendation in retail evidence | 15 |
| 4 | Compare fixed, trained and Switchyard routing | 15 |
| 5 | Analyze model cost and projected differences | 15 |
| 6 | Defend the recommendation, check access and clean up | 10 |
| Questions and recovery | | 5 |

Bring basic command-line and container familiarity. Open your LiveLabs environment details for the VM address, SSH key and personal app login. No personal model-vendor API key is required: the VM's instance principal signs OCI inference requests.

The assistant recommends actions; it does not move stock or place orders. Policy retrieval uses lexical matching over the supplied fictional document, alongside read-only inventory tools. Keep model inference cost separate from the recommendation's freight cost.
