

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SyncTopologySourceResultSnapshotStatus(enum.StrEnum):
    OK = "ok"
    PARTIAL = "partial"
    FAILED = "failed"
    EMPTY = "empty"

    def visit(
        self,
        ok: typing.Callable[[], T_Result],
        partial: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        empty: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SyncTopologySourceResultSnapshotStatus.OK:
            return ok()
        if self is SyncTopologySourceResultSnapshotStatus.PARTIAL:
            return partial()
        if self is SyncTopologySourceResultSnapshotStatus.FAILED:
            return failed()
        if self is SyncTopologySourceResultSnapshotStatus.EMPTY:
            return empty()
