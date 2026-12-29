

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MemorySettingsChangedReview(enum.StrEnum):
    APPLY = "apply"
    ASK = "ask"

    def visit(self, apply: typing.Callable[[], T_Result], ask: typing.Callable[[], T_Result]) -> T_Result:
        if self is MemorySettingsChangedReview.APPLY:
            return apply()
        if self is MemorySettingsChangedReview.ASK:
            return ask()
