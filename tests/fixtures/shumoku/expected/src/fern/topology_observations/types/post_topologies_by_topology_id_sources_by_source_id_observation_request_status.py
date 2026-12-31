

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostTopologiesByTopologyIdSourcesBySourceIdObservationRequestStatus(enum.StrEnum):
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
        if self is PostTopologiesByTopologyIdSourcesBySourceIdObservationRequestStatus.OK:
            return ok()
        if self is PostTopologiesByTopologyIdSourcesBySourceIdObservationRequestStatus.PARTIAL:
            return partial()
        if self is PostTopologiesByTopologyIdSourcesBySourceIdObservationRequestStatus.FAILED:
            return failed()
        if self is PostTopologiesByTopologyIdSourcesBySourceIdObservationRequestStatus.EMPTY:
            return empty()
