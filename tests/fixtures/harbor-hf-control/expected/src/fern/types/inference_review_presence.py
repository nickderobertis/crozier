

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class InferenceReviewPresence(enum.StrEnum):
    CONFIGURED = "configured"
    MISSING = "missing"

    def visit(self, configured: typing.Callable[[], T_Result], missing: typing.Callable[[], T_Result]) -> T_Result:
        if self is InferenceReviewPresence.CONFIGURED:
            return configured()
        if self is InferenceReviewPresence.MISSING:
            return missing()
