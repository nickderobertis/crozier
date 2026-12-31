

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SessionDtoFeeLevel(enum.StrEnum):
    """
    The default fee level
    """

    MEDIUM = "MEDIUM"
    HIGH = "HIGH"

    def visit(self, medium: typing.Callable[[], T_Result], high: typing.Callable[[], T_Result]) -> T_Result:
        if self is SessionDtoFeeLevel.MEDIUM:
            return medium()
        if self is SessionDtoFeeLevel.HIGH:
            return high()
