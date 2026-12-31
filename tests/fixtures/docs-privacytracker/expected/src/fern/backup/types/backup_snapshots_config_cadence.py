

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class BackupSnapshotsConfigCadence(enum.StrEnum):
    OFF = "off"
    DAILY = "daily"
    WEEKLY = "weekly"
    MONTHLY = "monthly"

    def visit(
        self,
        off: typing.Callable[[], T_Result],
        daily: typing.Callable[[], T_Result],
        weekly: typing.Callable[[], T_Result],
        monthly: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BackupSnapshotsConfigCadence.OFF:
            return off()
        if self is BackupSnapshotsConfigCadence.DAILY:
            return daily()
        if self is BackupSnapshotsConfigCadence.WEEKLY:
            return weekly()
        if self is BackupSnapshotsConfigCadence.MONTHLY:
            return monthly()
