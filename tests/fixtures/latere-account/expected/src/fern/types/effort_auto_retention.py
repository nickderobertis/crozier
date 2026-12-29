

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EffortAutoRetention(enum.StrEnum):
    """
    Whether Auto's decision about a message of the caller's may be kept: `provider` while the decision model reading it may keep a request, `none` otherwise, which it is while Auto reads the shape alone or Zero data retention is on for the caller in the token's context.
    """

    NONE = "none"
    PROVIDER = "provider"

    def visit(self, none: typing.Callable[[], T_Result], provider: typing.Callable[[], T_Result]) -> T_Result:
        if self is EffortAutoRetention.NONE:
            return none()
        if self is EffortAutoRetention.PROVIDER:
            return provider()
