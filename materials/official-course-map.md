# Course 5: The FDE Playbook - course map

Outline approved 2026-12-25 (six sessions, AWS lab, mock interview day). Full outline: `~/claude works/career/Learning/aws-course-5-outline.html`.

| Session | Days | Status |
|---|---|---|
| 1 Find the real problem | 1-3 | Built |
| 2 Cut it to 30 days | 4-5 | Built |
| 3 Build inside their walls | 6-15 | Built |
| 4 The bad Tuesday | 16-20 | Built |
| 5 Leave it running | 21-30 | Built |
| AWS lab: work as a guest | after 5 | Built, never run on a real AWS account |
| 6 Tell the story, then mock interview day | - | Built |

Published 2026-12-25.

Customer work (handover, mock interviews) is taught here once. The Google Cloud plan's course 10 keeps only its Google parts.

## Session 1 facts
- Case and data are constructed. `make_letters.py` writes the same 300 letters each time.
- 247 booked, average 7.4 days. Without the wait for typing: 6.1. Without the wait for missing details: 4.4.
- 53 open, 46 of them waiting for the doctor's answer. Session 2 starts from these numbers.
- Job postings: 46 read 2026-12-25 (OpenAI 31, AWS 12, Anthropic 3). Word counts are rough, and OpenAI repeats its text per city.
- Seams: the first meeting is in learn-asking-right-questions-as-ai-with-phoebe; who decides is in learn-stakeholder-management-with-phoebe.

## Later sessions
- Days are working days, six weeks. Day 1 is Monday 11 January 2027, and the bad Tuesday is 2 February (day 17).
- Session 2: musts alone, half ready by day 8.8 after day 5. First release (message + form) is ready in 90% of 1,000 runs. The page exercise uses the same tasks and guesses.
- Session 4: the fault is dates sorted as text. Harmless inside one month. 4 letters left out, on 1 and 2 February.
- Lab: AWS facts read 2026-12-25 (external ID, service role, S3 events, prices, Free plan). Not confirmed: the S3 request price, and what happens to open sessions when a role is deleted. The guide says so.
- Lab test: both templates pass cfn-lint; importer and guest limits tested on moto. Moto checks resource names for S3 only, and does not create the S3 notification. The deploy role's own permissions are untested.
