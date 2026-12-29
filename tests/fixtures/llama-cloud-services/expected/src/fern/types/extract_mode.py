

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ExtractMode(enum.StrEnum):
    """
    Extraction mode options.
    """

    FAST = "FAST"
    BALANCED = "BALANCED"
    PREMIUM = "PREMIUM"
    MULTIMODAL = "MULTIMODAL"

    def visit(
        self,
        fast: typing.Callable[[], T_Result],
        balanced: typing.Callable[[], T_Result],
        premium: typing.Callable[[], T_Result],
        multimodal: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ExtractMode.FAST:
            return fast()
        if self is ExtractMode.BALANCED:
            return balanced()
        if self is ExtractMode.PREMIUM:
            return premium()
        if self is ExtractMode.MULTIMODAL:
            return multimodal()
