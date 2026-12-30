

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EffortModelRetention(enum.StrEnum):
    """
    Whether a request on the model can be kept: `none` when no provider that serves it keeps a request, or, while Zero data retention is on, when its requests go only to such providers; `provider` when one may. Absent when not known.
    """

    NONE = "none"
    PROVIDER = "provider"

    def visit(self, none: typing.Callable[[], T_Result], provider: typing.Callable[[], T_Result]) -> T_Result:
        if self is EffortModelRetention.NONE:
            return none()
        if self is EffortModelRetention.PROVIDER:
            return provider()
