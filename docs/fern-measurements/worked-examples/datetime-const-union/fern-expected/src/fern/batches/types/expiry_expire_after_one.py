

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ExpiryExpireAfterOne(enum.StrEnum):
    NOW = "now"

    def visit(self, now: typing.Callable[[], T_Result]) -> T_Result:
        if self is ExpiryExpireAfterOne.NOW:
            return now()
