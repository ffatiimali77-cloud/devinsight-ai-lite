# API documentation

## Setup and run
```
pip install -r requirements.txt
uvicorn backend.main:app --reload
```
Tables are created automatically in `devinsight.db` on first start. Set `DATABASE_URL` to use another SQLite file.
Interactive documentation: http://127.0.0.1:8000/docs
Tests: `python -m pytest`

## Design choices
- The server controls `id`, `reporter_id`, `created_at`, `updated_at`; new issues are `open`.
- Status changes: open → in_progress → closed → open. Others return 409.
- Sign-in and role checks (FR-01, FR-04, NFR-03) are not implemented yet: all issues belong to a demo user and anyone can call every endpoint. Run locally only.
- Comment and suggestion tables exist; they have no endpoints yet.

## Recorded requests and responses

### Create
`POST /issues`
```json
{"title": "Login button does not respond", "priority": "high"}
```
Response: **201**
```json
{
  "id": 1,
  "reporter_id": 1,
  "title": "Login button does not respond",
  "description": "",
  "priority": "high",
  "status": "open",
  "created_at": "2026-12-31T17:42:22.332281",
  "updated_at": "2026-12-31T17:42:22.332293"
}
```

### Read after restarting the server (persistence)
`GET /issues/1`
Response: **200**
```json
{
  "id": 1,
  "reporter_id": 1,
  "title": "Login button does not respond",
  "description": "",
  "priority": "high",
  "status": "open",
  "created_at": "2026-12-31T17:42:22.332281",
  "updated_at": "2026-12-31T17:42:22.332293"
}
```

### List with filters
`GET /issues?q=login&status=open`
Response: **200**
```json
[
  {
    "id": 1,
    "reporter_id": 1,
    "title": "Login button does not respond",
    "description": "",
    "priority": "high",
    "status": "open",
    "created_at": "2026-12-31T17:42:22.332281",
    "updated_at": "2026-12-31T17:42:22.332293"
  }
]
```

### Update
`PATCH /issues/1`
```json
{"status": "in_progress"}
```
Response: **200**
```json
{
  "id": 1,
  "reporter_id": 1,
  "title": "Login button does not respond",
  "description": "",
  "priority": "high",
  "status": "in_progress",
  "created_at": "2026-12-31T17:42:22.332281",
  "updated_at": "2026-12-31T17:42:25.664190"
}
```

### Invalid input
`POST /issues`
```json
{"title": ""}
```
Response: **422**
```json
{
  "detail": [
    {
      "type": "string_too_short",
      "loc": [
        "body",
        "title"
      ],
      "msg": "String should have at least 1 character",
      "input": "",
      "ctx": {
        "min_length": 1
      }
    }
  ]
}
```

### Status change not allowed
`PATCH /issues/1`
```json
{"status": "open"}
```
Response: **409**
```json
{
  "detail": "Cannot change status from in_progress to open"
}
```

### Delete
`DELETE /issues/1`
Response: **204**

### Unknown ID
`GET /issues/1`
Response: **404**
```json
{
  "detail": "Issue not found"
}
```
