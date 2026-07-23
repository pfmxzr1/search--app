from src.modules.search.application.search_questions import SearchQuestionsUseCase
from src.modules.search.infrastructure.repositories.question_repository import (
    QuestionRepository,
)


class SearchController:
    def __init__(self) -> None:
        self.use_case = SearchQuestionsUseCase(QuestionRepository())

    def search_questions(self, keyword: str) -> dict:
        return self.use_case.execute(keyword)
