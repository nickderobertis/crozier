

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TopologyObservationStatus(enum.StrEnum):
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
        if self is TopologyObservationStatus.OK:
            return ok()
        if self is TopologyObservationStatus.PARTIAL:
            return partial()
        if self is TopologyObservationStatus.FAILED:
            return failed()
        if self is TopologyObservationStatus.EMPTY:
            return empty()
