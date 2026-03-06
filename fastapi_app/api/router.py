from fastapi import APIRouter

from fastapi_app.api.routes import category_router, todo_router


api_router = APIRouter()
api_router.include_router(category_router)
api_router.include_router(todo_router)
