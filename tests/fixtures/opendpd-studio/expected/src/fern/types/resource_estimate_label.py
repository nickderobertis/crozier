

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ResourceEstimateLabel(enum.StrEnum):
    THEORETICAL = "theoretical"

    def visit(self, theoretical: typing.Callable[[], T_Result]) -> T_Result:
        if self is ResourceEstimateLabel.THEORETICAL:
            return theoretical()
