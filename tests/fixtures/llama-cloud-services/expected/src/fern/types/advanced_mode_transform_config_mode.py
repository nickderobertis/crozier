

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AdvancedModeTransformConfigMode(enum.StrEnum):
    ADVANCED = "advanced"

    def visit(self, advanced: typing.Callable[[], T_Result]) -> T_Result:
        if self is AdvancedModeTransformConfigMode.ADVANCED:
            return advanced()
