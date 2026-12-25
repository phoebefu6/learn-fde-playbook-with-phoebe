<!-- learn-with-phoebe hub banner -->
> ### 📚 Part of [**Learn with Phoebe**](https://phoebefu6.github.io/learn-with-phoebe/)
> The shelf of 261 free, hands-on courses on AI, data, and the craft around them. **[Browse every course ↗](https://phoebefu6.github.io/learn-with-phoebe/)**
<!-- /learn-with-phoebe hub banner -->

# Learn The FDE Playbook with Phoebe

Six sessions, one AWS lab and a mock interview day for people who want to be a forward deployed engineer. You run one 30-day
project at a customer, from a vague request to the day you leave. A 25-minute Python drill in each session. By Phoebe Fu.

- `index.html` - landing page and knowledge map
- `courses/01..06` - the sessions
- `courses/aws-lab.html` - the lab guide, after session 5
- `courses/mock-interview.html` - four rounds in about three hours; `courses/customer-sheet.html` is for the friend who helps
- `starter/session-01..06` - the drills: `drill.py` to fill in, `test_drill.py`, `solution.py` and data. Standard library only
- `starter/mock-interview` - the live build task. Do not read it before the day
- `lab/` - the letter importer for AWS: two CloudFormation templates and one function

Run a drill: `cd starter/session-01 && python3 -m unittest -v`. Run the tests against the worked answer:
`DRILL=solution python3 -m unittest -v`.

Brackenhall Clinics and all other customers are constructed for teaching. Nothing here is medical or legal advice. AWS facts were
read on AWS's own pages in December 2026 and change often. The lab creates resources in your AWS account: read the files in `lab/`
first, and remove everything when you finish. This is not an AWS product.
