# Design diagrams

## Use-case view
```mermaid
flowchart LR
  R([Reporter])
  V([Reviewer])
  subgraph S[DevInsight AI Lite]
    U1((Sign in))
    U2((Submit issue))
    U3((View and search issues))
    U4((Comment))
    U5((Update status))
    U6((Set priority))
    U7((View summary))
  end
  R --- U1
  R --- U2
  R --- U3
  R --- U4
  V --- U1
  V --- U3
  V --- U4
  V --- U5
  V --- U6
  V --- U7
```

## Entity-Relationship Diagram
```mermaid
erDiagram
  USER ||--o{ ISSUE : reports
  USER ||--o{ COMMENT : writes
  ISSUE ||--o{ COMMENT : has
  ISSUE ||--o| SUGGESTION : receives
  USER {
    int id PK
    string username UK
    string password_hash
    string role "reporter or reviewer"
  }
  ISSUE {
    int id PK
    int reporter_id FK
    string title
    string description
    string priority "low, medium, high"
    string status "open, in_progress, closed"
    datetime created_at
    datetime updated_at
  }
  COMMENT {
    int id PK
    int issue_id FK
    int author_id FK
    string body
    datetime created_at
  }
  SUGGESTION {
    int id PK
    int issue_id FK, UK
    string suggested_priority
    float confidence
    string model_version
  }
```
The suggestion is stored apart from `ISSUE.priority`, so the model never overwrites a human decision.

## System architecture
```mermaid
flowchart LR
  subgraph Client[Browser]
    UI[HTML and JavaScript pages]
  end
  subgraph Server[Python backend]
    API[REST API: sign-in and role checks]
    Logic[Validation and issue workflow]
  end
  DB[(SQLite database)]
  subgraph ML[Model boundary]
    Model[Priority suggestion]
  end
  UI -->|HTTP and JSON| API
  API --> Logic
  Logic -->|SQL| DB
  Logic -.->|title and description, 3 s timeout| Model
  Model -.->|priority and confidence| Logic
```

### Design decisions
- The browser never accesses the database, so all rules and role checks stay in the backend.
- A Python backend reuses the Week 01 validation code.
- SQLite needs no separate server, which is enough for this project's size.
- The model is optional: a failure does not block issue submission.
