

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AccountTrustLevel(enum.StrEnum):
    """
    ~
    """

    LOCKED = "LOCKED"
    SUSPENDED = "SUSPENDED"
    PROBATION = "PROBATION"
    NORMAL = "NORMAL"
    TRUSTED = "TRUSTED"

    def visit(
        self,
        locked: typing.Callable[[], T_Result],
        suspended: typing.Callable[[], T_Result],
        probation: typing.Callable[[], T_Result],
        normal: typing.Callable[[], T_Result],
        trusted: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AccountTrustLevel.LOCKED:
            return locked()
        if self is AccountTrustLevel.SUSPENDED:
            return suspended()
        if self is AccountTrustLevel.PROBATION:
            return probation()
        if self is AccountTrustLevel.NORMAL:
            return normal()
        if self is AccountTrustLevel.TRUSTED:
            return trusted()
