

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class StreamEventAutomationAction(enum.StrEnum):
    CREATED = "created"
    UPDATED = "updated"

    def visit(self, created: typing.Callable[[], T_Result], updated: typing.Callable[[], T_Result]) -> T_Result:
        if self is StreamEventAutomationAction.CREATED:
            return created()
        if self is StreamEventAutomationAction.UPDATED:
            return updated()
