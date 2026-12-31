

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PutApiV2TimersIdActionRequestAction(enum.StrEnum):
    EXECUTE_NOW = "execute_now"

    def visit(self, execute_now: typing.Callable[[], T_Result]) -> T_Result:
        if self is PutApiV2TimersIdActionRequestAction.EXECUTE_NOW:
            return execute_now()
