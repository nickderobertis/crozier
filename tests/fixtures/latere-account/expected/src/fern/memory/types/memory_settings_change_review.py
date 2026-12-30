

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class MemorySettingsChangeReview(enum.StrEnum):
    APPLY = "apply"
    ASK = "ask"

    def visit(self, apply: typing.Callable[[], T_Result], ask: typing.Callable[[], T_Result]) -> T_Result:
        if self is MemorySettingsChangeReview.APPLY:
            return apply()
        if self is MemorySettingsChangeReview.ASK:
            return ask()
