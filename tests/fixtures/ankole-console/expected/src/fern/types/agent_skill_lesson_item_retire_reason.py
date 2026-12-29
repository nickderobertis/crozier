

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AgentSkillLessonItemRetireReason(enum.StrEnum):
    HUMAN_REVOKED = "human_revoked"
    LAPSED = "lapsed"
    OBSOLETE = "obsolete"

    def visit(
        self,
        human_revoked: typing.Callable[[], T_Result],
        lapsed: typing.Callable[[], T_Result],
        obsolete: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AgentSkillLessonItemRetireReason.HUMAN_REVOKED:
            return human_revoked()
        if self is AgentSkillLessonItemRetireReason.LAPSED:
            return lapsed()
        if self is AgentSkillLessonItemRetireReason.OBSOLETE:
            return obsolete()
