

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiSyncStatusResponseCadence(enum.StrEnum):
    DAILY = "daily"
    WEEKLY = "weekly"
    OFF = "off"

    def visit(
        self,
        daily: typing.Callable[[], T_Result],
        weekly: typing.Callable[[], T_Result],
        off: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetApiSyncStatusResponseCadence.DAILY:
            return daily()
        if self is GetApiSyncStatusResponseCadence.WEEKLY:
            return weekly()
        if self is GetApiSyncStatusResponseCadence.OFF:
            return off()
