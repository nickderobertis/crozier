

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ContextJointResponseMode(enum.StrEnum):
    JOINT = "joint"

    def visit(self, joint: typing.Callable[[], T_Result]) -> T_Result:
        if self is ContextJointResponseMode.JOINT:
            return joint()
