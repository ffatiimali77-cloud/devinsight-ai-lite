"""Browser pages. Reading is done here; changes go through the JSON API with fetch."""
from pathlib import Path

from fastapi import APIRouter, Depends, Request
from fastapi.templating import Jinja2Templates
from sqlalchemy import select
from sqlalchemy.orm import Session

from .database import get_db
from .models import Issue

router = APIRouter(include_in_schema=False)
templates = Jinja2Templates(directory=Path(__file__).parent / "templates")


def page(request, name, status_code=200, **data):
    return templates.TemplateResponse(request, name, data, status_code=status_code)


def show(request, db, issue_id, name):
    issue = db.get(Issue, issue_id) if 0 < issue_id < 2**63 else None
    if issue is None:
        return page(request, "missing.html", 404)
    return page(request, name, issue=issue)


@router.get("/")
def issue_list(request: Request, q: str = "", status: str = "", priority: str = "",
               db: Session = Depends(get_db)):
    query = select(Issue).order_by(Issue.id.desc())
    if q:
        query = query.where(Issue.title.icontains(q, autoescape=True))
    if status:
        query = query.where(Issue.status == status)
    if priority:
        query = query.where(Issue.priority == priority)
    return page(request, "list.html", issues=db.scalars(query).all(),
                q=q, status=status, priority=priority)


@router.get("/new")
def new_issue(request: Request):
    return page(request, "form.html", issue=None)


@router.get("/view/{issue_id}")
def view_issue(request: Request, issue_id: int, db: Session = Depends(get_db)):
    return show(request, db, issue_id, "detail.html")


@router.get("/edit/{issue_id}")
def edit_issue(request: Request, issue_id: int, db: Session = Depends(get_db)):
    return show(request, db, issue_id, "form.html")
