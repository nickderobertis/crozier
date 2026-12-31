

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UpgradableAppInfoStatus(enum.StrEnum):
    IDLE = "idle"
    UPDATING = "updating"

    def visit(self, idle: typing.Callable[[], T_Result], updating: typing.Callable[[], T_Result]) -> T_Result:
        if self is UpgradableAppInfoStatus.IDLE:
            return idle()
        if self is UpgradableAppInfoStatus.UPDATING:
            return updating()
