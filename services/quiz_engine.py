import json
from pathlib import Path
from typing import Any

TYPE_PRIORITY: tuple[str, ...] = (
    "analytical",
    "humanitarian",
    "creative",
    "practical",
)


class QuizEngine:
    """Загрузка вопросов теста и подсчёт результата."""

    def __init__(self, quiz_path: Path) -> None:
        with quiz_path.open(encoding="utf-8") as quiz_file:
            self._data: dict[str, Any] = json.load(quiz_file)

    @property
    def title(self) -> str:
        return self._data["title"]

    @property
    def description(self) -> str:
        return self._data["description"]

    @property
    def questions(self) -> list[dict[str, Any]]:
        return self._data["questions"]

    @property
    def total_questions(self) -> int:
        return len(self.questions)

    def get_question(self, index: int) -> dict[str, Any]:
        return self.questions[index]

    @staticmethod
    def create_empty_scores() -> dict[str, int]:
        return {thinking_type: 0 for thinking_type in TYPE_PRIORITY}

    @staticmethod
    def add_score(scores: dict[str, int], thinking_type: str) -> None:
        scores[thinking_type] = scores.get(thinking_type, 0) + 1

    @staticmethod
    def calculate_result(scores: dict[str, int]) -> str:
        max_score = max(scores.values())
        for thinking_type in TYPE_PRIORITY:
            if scores.get(thinking_type, 0) == max_score:
                return thinking_type
        return TYPE_PRIORITY[0]
