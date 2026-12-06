

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ModelEndpointStatus(enum.StrEnum):
    READY = "READY"
    UPDATE_PENDING = "UPDATE_PENDING"
    UPDATE_IN_PROGRESS = "UPDATE_IN_PROGRESS"
    UPDATE_FAILED = "UPDATE_FAILED"
    DELETE_IN_PROGRESS = "DELETE_IN_PROGRESS"

    def visit(
        self,
        ready: typing.Callable[[], T_Result],
        update_pending: typing.Callable[[], T_Result],
        update_in_progress: typing.Callable[[], T_Result],
        update_failed: typing.Callable[[], T_Result],
        delete_in_progress: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ModelEndpointStatus.READY:
            return ready()
        if self is ModelEndpointStatus.UPDATE_PENDING:
            return update_pending()
        if self is ModelEndpointStatus.UPDATE_IN_PROGRESS:
            return update_in_progress()
        if self is ModelEndpointStatus.UPDATE_FAILED:
            return update_failed()
        if self is ModelEndpointStatus.DELETE_IN_PROGRESS:
            return delete_in_progress()
