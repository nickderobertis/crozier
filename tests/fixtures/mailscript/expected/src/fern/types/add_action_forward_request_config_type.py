

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AddActionForwardRequestConfigType(enum.StrEnum):
    FORWARD = "forward"

    def visit(self, forward: typing.Callable[[], T_Result]) -> T_Result:
        if self is AddActionForwardRequestConfigType.FORWARD:
            return forward()
