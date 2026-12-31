

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CreateConnectionRequestFeeLevel(enum.StrEnum):
    """
    The default fee level. Valid values are `MEDIUM` and `HIGH`.
    """

    MEDIUM = "MEDIUM"
    HIGH = "HIGH"

    def visit(self, medium: typing.Callable[[], T_Result], high: typing.Callable[[], T_Result]) -> T_Result:
        if self is CreateConnectionRequestFeeLevel.MEDIUM:
            return medium()
        if self is CreateConnectionRequestFeeLevel.HIGH:
            return high()
