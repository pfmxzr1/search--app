from src.modules.search.domain.entities.question import Question


class QuestionRepository:
    def __init__(self) -> None:
        self._questions = [
            Question(
                id=1,
                title="一元二次方程的解法",
                content="已知方程 x^2 - 5x + 6 = 0，求解。",
                answer="x = 2 或 x = 3",
                tags=["数学", "一元二次方程"],
            ),
            Question(
                id=2,
                title="三角形内角和",
                content="三角形三个内角的和是多少？",
                answer="180度",
                tags=["数学", "几何"],
            ),
            Question(
                id=3,
                title="酸碱中和反应",
                content="酸和碱发生中和反应后会生成什么？",
                answer="盐和水",
                tags=["化学", "酸碱"],
            ),
            Question(
                id=4,
                title="光合作用",
                content="植物进行光合作用的主要场所是什么？",
                answer="叶绿体",
                tags=["生物", "植物"],
            ),
            Question(
                id=5,
                title="数据库索引作用",
                content="数据库中索引的主要作用是什么？",
                answer="加快数据检索速度",
                tags=["计算机", "数据库"],
            ),
        ]

    def list_all(self) -> list[Question]:
        return self._questions
