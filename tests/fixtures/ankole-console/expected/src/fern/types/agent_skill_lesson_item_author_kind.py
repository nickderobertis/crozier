

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AgentSkillLessonItemAuthorKind(enum.StrEnum):
    DREAMING = "dreaming"
    HUMAN = "human"

    def visit(self, dreaming: typing.Callable[[], T_Result], human: typing.Callable[[], T_Result]) -> T_Result:
        if self is AgentSkillLessonItemAuthorKind.DREAMING:
            return dreaming()
        if self is AgentSkillLessonItemAuthorKind.HUMAN:
            return human()
