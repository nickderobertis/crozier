

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MemorySettingsReview(enum.StrEnum):
    """
    What happens to what tidying memory changed at night: `apply` applies it and shows the person what changed, `ask` holds it for their OK. `apply` by default.
    """

    APPLY = "apply"
    ASK = "ask"

    def visit(self, apply: typing.Callable[[], T_Result], ask: typing.Callable[[], T_Result]) -> T_Result:
        if self is MemorySettingsReview.APPLY:
            return apply()
        if self is MemorySettingsReview.ASK:
            return ask()
