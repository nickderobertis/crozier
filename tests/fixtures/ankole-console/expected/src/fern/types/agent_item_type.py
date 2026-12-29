

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AgentItemType(enum.StrEnum):
    AI_COLLEAGUE = "ai_colleague"

    def visit(self, ai_colleague: typing.Callable[[], T_Result]) -> T_Result:
        if self is AgentItemType.AI_COLLEAGUE:
            return ai_colleague()
