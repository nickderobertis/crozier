

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class AgentUpdateRequestGroupMemoryDisclosureMode(enum.StrEnum):
    STRICT = "strict"
    RELAXED = "relaxed"

    def visit(self, strict: typing.Callable[[], T_Result], relaxed: typing.Callable[[], T_Result]) -> T_Result:
        if self is AgentUpdateRequestGroupMemoryDisclosureMode.STRICT:
            return strict()
        if self is AgentUpdateRequestGroupMemoryDisclosureMode.RELAXED:
            return relaxed()
