

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantsApiResponseFormatOptionZero(enum.StrEnum):
    """
    `auto` is the default value
    """

    AUTO = "auto"

    def visit(self, auto: typing.Callable[[], T_Result]) -> T_Result:
        if self is AssistantsApiResponseFormatOptionZero.AUTO:
            return auto()
