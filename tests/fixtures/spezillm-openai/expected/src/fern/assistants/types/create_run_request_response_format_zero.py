

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CreateRunRequestResponseFormatZero(enum.StrEnum):
    """
    `auto` is the default value
    """

    AUTO = "auto"

    def visit(self, auto: typing.Callable[[], T_Result]) -> T_Result:
        if self is CreateRunRequestResponseFormatZero.AUTO:
            return auto()
