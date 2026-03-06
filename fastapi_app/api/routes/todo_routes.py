from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from fastapi_app.api.dependencies import get_db_session
from fastapi_app.models import Category, Todo
from fastapi_app.schemas import TodoCreate, TodoResponse, TodoUpdate


router = APIRouter(prefix="/todos", tags=["todos"])


@router.post("", response_model=TodoResponse, status_code=status.HTTP_201_CREATED)
def create_todo(payload: TodoCreate, session: Session = Depends(get_db_session)) -> Todo:
    if payload.category_id is not None and not session.get(Category, payload.category_id):
        raise HTTPException(status_code=404, detail="Category not found")

    todo = Todo(
        title=payload.title,
        description=payload.description,
        done=payload.done,
        priority=payload.priority,
        category_id=payload.category_id,
    )
    session.add(todo)
    session.commit()
    session.refresh(todo)
    return todo


@router.get("", response_model=list[TodoResponse])
def list_todos(
    category_id: int | None = Query(default=None),
    done: bool | None = Query(default=None),
    session: Session = Depends(get_db_session),
) -> list[Todo]:
    query = select(Todo).order_by(Todo.id)

    if category_id is not None:
        query = query.where(Todo.category_id == category_id)
    if done is not None:
        query = query.where(Todo.done == done)

    return session.scalars(query).all()


@router.get("/{todo_id}", response_model=TodoResponse)
def get_todo(todo_id: int, session: Session = Depends(get_db_session)) -> Todo:
    todo = session.get(Todo, todo_id)
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo


@router.put("/{todo_id}", response_model=TodoResponse)
def update_todo(
    todo_id: int,
    payload: TodoUpdate,
    session: Session = Depends(get_db_session),
) -> Todo:
    todo = session.get(Todo, todo_id)
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")

    if payload.category_id is not None and not session.get(Category, payload.category_id):
        raise HTTPException(status_code=404, detail="Category not found")

    todo.title = payload.title
    todo.description = payload.description
    todo.done = payload.done
    todo.priority = payload.priority
    todo.category_id = payload.category_id
    session.commit()
    session.refresh(todo)
    return todo


@router.delete("/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_todo(todo_id: int, session: Session = Depends(get_db_session)) -> None:
    todo = session.get(Todo, todo_id)
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")

    session.delete(todo)
    session.commit()
    return None
