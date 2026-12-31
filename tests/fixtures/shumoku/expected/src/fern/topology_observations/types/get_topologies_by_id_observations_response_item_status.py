

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetTopologiesByIdObservationsResponseItemStatus(enum.StrEnum):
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
        if self is GetTopologiesByIdObservationsResponseItemStatus.OK:
            return ok()
        if self is GetTopologiesByIdObservationsResponseItemStatus.PARTIAL:
            return partial()
        if self is GetTopologiesByIdObservationsResponseItemStatus.FAILED:
            return failed()
        if self is GetTopologiesByIdObservationsResponseItemStatus.EMPTY:
            return empty()
