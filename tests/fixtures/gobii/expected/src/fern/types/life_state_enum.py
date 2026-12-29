

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LifeStateEnum(enum.StrEnum):
    """
    * `active` - Active
    * `expired` - Expired
    """

    ACTIVE = "active"
    EXPIRED = "expired"

    def visit(self, active: typing.Callable[[], T_Result], expired: typing.Callable[[], T_Result]) -> T_Result:
        if self is LifeStateEnum.ACTIVE:
            return active()
        if self is LifeStateEnum.EXPIRED:
            return expired()
