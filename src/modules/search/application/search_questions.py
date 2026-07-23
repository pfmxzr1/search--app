from src.modules.search.domain.services.match_questions import match_questions
from src.modules.search.infrastructure.repositories.question_repository import (
    QuestionRepository,
)


class SearchQuestionsUseCase:
    def __init__(self, repository: QuestionRepository) -> None:
        self.repository = repository

    def execute(self, keyword: str) -> dict:
        questions = self.repository.list_all()
        results = match_questions(keyword, questions)

        return {
            "keyword": keyword,
            "count": len(results),
            "results": [question.model_dump() for question in results],
        }
