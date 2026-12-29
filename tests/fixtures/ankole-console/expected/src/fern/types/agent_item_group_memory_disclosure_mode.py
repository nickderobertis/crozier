

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AgentItemGroupMemoryDisclosureMode(enum.StrEnum):
    STRICT = "strict"
    RELAXED = "relaxed"

    def visit(self, strict: typing.Callable[[], T_Result], relaxed: typing.Callable[[], T_Result]) -> T_Result:
        if self is AgentItemGroupMemoryDisclosureMode.STRICT:
            return strict()
        if self is AgentItemGroupMemoryDisclosureMode.RELAXED:
            return relaxed()
