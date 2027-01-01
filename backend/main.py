"""Issue-management API. Run: uvicorn backend.main:app --reload"""
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import Depends, FastAPI, HTTPException, Request, Response
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from .database import Base, SessionLocal, engine, get_db
from .models import Issue, User
from .web import router as web_router
from .schemas import IssueCreate, IssueOut, IssueUpdate, Priority, Status

ALLOWED_CHANGES = {"open": "in_progress", "in_progress": "closed", "closed": "open"}


@asynccontextmanager
async def lifespan(_app):
    Base.metadata.create_all(engine)
    # Sign-in is not built yet, so new issues belong to this demo user
    with SessionLocal() as db:
        if db.get(User, 1) is None:
            db.add(User(id=1, username="demo", password_hash="!disabled", role="reporter"))
            db.commit()
    yield


app = FastAPI(title="DevInsight AI Lite API", lifespan=lifespan)
app.include_router(web_router)
app.mount("/static", StaticFiles(directory=Path(__file__).parent / "static"), name="static")


@app.exception_handler(SQLAlchemyError)
def database_error(_request: Request, _error: SQLAlchemyError):
    return JSONResponse(status_code=500, content={"detail": "Database error"})


def find_issue(issue_id: int, db: Session = Depends(get_db)):
    if not 0 < issue_id < 2**63:
        raise HTTPException(404, "Issue not found")
    issue = db.get(Issue, issue_id)
    if issue is None:
        raise HTTPException(404, "Issue not found")
    return issue


@app.post("/issues", response_model=IssueOut, status_code=201)
def create_issue(data: IssueCreate, db: Session = Depends(get_db)):
    issue = Issue(reporter_id=1, **data.model_dump())
    db.add(issue)
    db.commit()
    db.refresh(issue)
    return issue


@app.get("/issues", response_model=list[IssueOut])
def list_issues(q: str | None = None, status: Status | None = None,
                priority: Priority | None = None, db: Session = Depends(get_db)):
    query = select(Issue).order_by(Issue.id)
    if q:
        query = query.where(Issue.title.icontains(q, autoescape=True))
    if status:
        query = query.where(Issue.status == status)
    if priority:
        query = query.where(Issue.priority == priority)
    return db.scalars(query).all()


@app.get("/issues/{issue_id}", response_model=IssueOut)
def get_issue(issue: Issue = Depends(find_issue)):
    return issue


@app.patch("/issues/{issue_id}", response_model=IssueOut)
def update_issue(data: IssueUpdate, issue: Issue = Depends(find_issue),
                 db: Session = Depends(get_db)):
    changes = data.model_dump(exclude_unset=True)
    new_status = changes.get("status", issue.status)
    if new_status != issue.status and ALLOWED_CHANGES[issue.status] != new_status:
        raise HTTPException(409, f"Cannot change status from {issue.status} to {new_status}")
    for name, value in changes.items():
        setattr(issue, name, value)
    db.commit()
    db.refresh(issue)
    return issue


@app.delete("/issues/{issue_id}", status_code=204)
def delete_issue(issue: Issue = Depends(find_issue), db: Session = Depends(get_db)):
    db.delete(issue)
    db.commit()
    return Response(status_code=204)
