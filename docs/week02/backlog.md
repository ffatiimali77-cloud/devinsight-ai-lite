# User stories, acceptance criteria and backlog

Priority: **P1** = first complete workflow, **P2** = next, **P3** = later. Assignee for all items: Fatima Ali.

| Order | ID | Priority | User story | Acceptance criteria (visible result) | Requirements |
|---|---|---|---|---|---|
| 1 | US-01 | P1 | As a user, I want to sign in so that I see what my role allows. | Correct details open the issue list; wrong details show an error and no data. | FR-01, NFR-02 |
| 2 | US-02 | P1 | As a reporter, I want to submit an issue so that it can be fixed. | A valid form creates an `open` issue with an ID; an empty title shows an error and saves nothing. | FR-02, FR-03, NFR-04 |
| 3 | US-03 | P1 | As a user, I want to view issues so that I can follow progress. | A reporter sees only their issues; a reviewer sees all of them. | FR-04, NFR-03 |
| 4 | US-04 | P1 | As a reviewer, I want to update status so that progress is clear. | `open → in_progress → closed` is saved and shown; `open → closed` is refused; a reporter gets 403. | FR-06, NFR-03 |
| 5 | US-05 | P2 | As a user, I want to search and filter so that I find issues quickly. | Keyword "login" with status `open` shows only matching issues; no match shows "No issues found"; NFR-01 is met. | FR-05, NFR-01 |
| 6 | US-06 | P2 | As a reviewer, I want to set priority and comment so that decisions are recorded. | The new priority and the comment (with author and time) remain after a page reload. | FR-07, FR-08 |
| 7 | US-07 | P3 | As a reviewer, I want a summary so that I see the workload. | Counts by status and priority match the stored issues. | FR-09 |
| 8 | US-08 | P3 | As a reviewer, I want a suggested priority so that triage is faster. | A new issue shows a suggestion that can be overridden; with the model off, submission still works. | FR-10, NFR-06 |

NFR-05 is checked by a timed trial of US-02 with one new user.

## Requirement to feature mapping
| Feature | Requirements | Stories |
|---|---|---|
| Authentication and roles | FR-01, NFR-02, NFR-03 | US-01 |
| Issue submission and validation | FR-02, FR-03, NFR-04, NFR-05 | US-02 |
| Issue list, search and filter | FR-04, FR-05, NFR-01 | US-03, US-05 |
| Review workflow | FR-06, FR-07, FR-08 | US-04, US-06 |
| Summary dashboard | FR-09 | US-07 |
| AI priority suggestion | FR-10, NFR-06 | US-08 |
