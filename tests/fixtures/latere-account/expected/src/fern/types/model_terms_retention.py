

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ModelTermsRetention(enum.StrEnum):
    """
    `none` when no provider that serves the model keeps a request, `provider` when a request may reach one that keeps it under its own terms. Absent when the terms are not known.
    """

    NONE = "none"
    PROVIDER = "provider"

    def visit(self, none: typing.Callable[[], T_Result], provider: typing.Callable[[], T_Result]) -> T_Result:
        if self is ModelTermsRetention.NONE:
            return none()
        if self is ModelTermsRetention.PROVIDER:
            return provider()
