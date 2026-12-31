

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LatestTopologySnapshotStatus(enum.StrEnum):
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
        if self is LatestTopologySnapshotStatus.OK:
            return ok()
        if self is LatestTopologySnapshotStatus.PARTIAL:
            return partial()
        if self is LatestTopologySnapshotStatus.FAILED:
            return failed()
        if self is LatestTopologySnapshotStatus.EMPTY:
            return empty()
