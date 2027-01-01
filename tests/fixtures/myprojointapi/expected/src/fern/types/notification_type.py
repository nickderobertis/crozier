

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NotificationType(enum.StrEnum):
    SOCIAL = "social"
    ACCOUNT = "account"

    def visit(self, social: typing.Callable[[], T_Result], account: typing.Callable[[], T_Result]) -> T_Result:
        if self is NotificationType.SOCIAL:
            return social()
        if self is NotificationType.ACCOUNT:
            return account()
