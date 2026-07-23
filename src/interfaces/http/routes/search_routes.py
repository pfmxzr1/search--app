from fastapi import APIRouter, Query

from src.interfaces.http.controllers.search_controller import SearchController


router = APIRouter()
controller = SearchController()


@router.get("/search")
def search_questions(keyword: str = Query(default="")) -> dict:
    return controller.search_questions(keyword)
