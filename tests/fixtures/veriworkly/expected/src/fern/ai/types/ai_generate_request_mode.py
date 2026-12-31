

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class AiGenerateRequestMode(enum.StrEnum):
    """
    Expert mode uses a stronger model at a higher credit cost.
    """

    STANDARD = "standard"
    EXPERT = "expert"

    def visit(self, standard: typing.Callable[[], T_Result], expert: typing.Callable[[], T_Result]) -> T_Result:
        if self is AiGenerateRequestMode.STANDARD:
            return standard()
        if self is AiGenerateRequestMode.EXPERT:
            return expert()
