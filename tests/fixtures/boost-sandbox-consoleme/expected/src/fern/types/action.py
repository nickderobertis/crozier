

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Action(enum.StrEnum):
    ATTACH = "attach"
    DETACH = "detach"

    def visit(self, attach: typing.Callable[[], T_Result], detach: typing.Callable[[], T_Result]) -> T_Result:
        if self is Action.ATTACH:
            return attach()
        if self is Action.DETACH:
            return detach()
