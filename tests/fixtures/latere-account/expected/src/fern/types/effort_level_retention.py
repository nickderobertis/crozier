

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EffortLevelRetention(enum.StrEnum):
    """
    Whether a request on the level can be kept. `none` when no provider of any model the level may run for the caller's context keeps a request, or, while Zero data retention is on, when the level runs, its requests going only to such providers; `provider` when one may keep it under its own terms. Absent when that is not known for every such model, or the level may run none.
    """

    NONE = "none"
    PROVIDER = "provider"

    def visit(self, none: typing.Callable[[], T_Result], provider: typing.Callable[[], T_Result]) -> T_Result:
        if self is EffortLevelRetention.NONE:
            return none()
        if self is EffortLevelRetention.PROVIDER:
            return provider()
