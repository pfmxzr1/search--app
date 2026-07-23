from src.modules.search.domain.entities.question import Question
#匹配题目

def match_questions(keyword: str, questions: list[Question]) -> list[Question]:
    normalized = keyword.strip().lower()

    if not normalized:
        return questions

    matched_questions: list[Question] = []

    for question in questions:
        haystack = " ".join(
            [
                question.title,
                question.content,
                question.answer,
                " ".join(question.tags),
            ]
        ).lower()

        if normalized in haystack:
            matched_questions.append(question)

    return matched_questions
