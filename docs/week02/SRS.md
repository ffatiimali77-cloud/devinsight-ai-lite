# Software Requirements Specification: DevInsight AI Lite

## 1. Purpose and scope
A small web system for reporting, reviewing and resolving software issues. It builds on the Week 01 issue-processing utility and reuses its fields and validation rules. A model that *suggests* a priority is planned for a later week.

Out of scope: email notifications, file attachments, multiple projects.

## 2. Users
| Role | What they do |
|---|---|
| Reporter | Signs in, submits issues, follows their status |
| Reviewer | Reviews all issues, sets priority, updates status, comments |

## 3. Main workflow
1. The reporter signs in and submits a title and description.
2. The system validates the input and saves the issue as `open`.
3. The reviewer finds it, checks it and confirms or changes the priority.
4. The reviewer starts work (`in_progress`) and adds comments.
5. The reviewer resolves it (`closed`). The reporter sees the new status.

### Unsuccessful actions
| Situation | System response |
|---|---|
| Wrong username or password | Sign-in refused with a general message |
| Empty title or invalid priority | Nothing saved; the field error is shown |
| Reporter tries to change status | Refused (HTTP 403) |
| Status change not allowed, e.g. `open` to `closed` | Refused (HTTP 409) |
| Issue ID does not exist | "Not found" (HTTP 404) |
| Model unavailable | Issue is still saved, without a suggestion |

Allowed status changes: `open → in_progress → closed`, and `closed → open` (reopen).

## 4. Functional requirements
| ID | Requirement |
|---|---|
| FR-01 | A user shall sign in with a username and password. |
| FR-02 | A reporter shall create an issue with a title (1-120 characters), description and priority (low, medium, high; default medium). |
| FR-03 | The system shall reject invalid input and name the invalid field. |
| FR-04 | A reporter shall see only their own issues; a reviewer shall see all issues. |
| FR-05 | A user shall search visible issues by title keyword and filter by status and priority. |
| FR-06 | A reviewer shall change status only along the allowed changes. |
| FR-07 | A reviewer shall change the priority of an issue. |
| FR-08 | A user who can see an issue shall add comments to it. |
| FR-09 | The system shall show issue counts by status and priority. |
| FR-10 | The system shall suggest a priority for a new issue; the reviewer makes the final decision. |

## 5. Nonfunctional requirements
| ID | Quality | Measurable condition |
|---|---|---|
| NFR-01 | Performance | The issue list responds within 2 seconds for 95% of requests with 1,000 stored issues on a local machine. |
| NFR-02 | Security | Passwords are stored only as salted hashes. |
| NFR-03 | Security | Role checks run in the backend on every protected request. |
| NFR-04 | Reliability | Saved issues remain after the backend restarts. |
| NFR-05 | Usability | A new user can submit an issue in under 2 minutes without help. |
| NFR-06 | Availability of core features | If the model fails or takes over 3 seconds, the issue is saved without a suggestion. |
