

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleCloudContentwarehouseV1ProjectStatusState(enum.StrEnum):
    """
    State of the project.
    """

    PROJECT_STATE_UNSPECIFIED = "PROJECT_STATE_UNSPECIFIED"
    PROJECT_STATE_PENDING = "PROJECT_STATE_PENDING"
    PROJECT_STATE_COMPLETED = "PROJECT_STATE_COMPLETED"
    PROJECT_STATE_FAILED = "PROJECT_STATE_FAILED"
    PROJECT_STATE_DELETING = "PROJECT_STATE_DELETING"
    PROJECT_STATE_DELETING_FAILED = "PROJECT_STATE_DELETING_FAILED"
    PROJECT_STATE_DELETED = "PROJECT_STATE_DELETED"
    PROJECT_STATE_NOT_FOUND = "PROJECT_STATE_NOT_FOUND"

    def visit(
        self,
        project_state_unspecified: typing.Callable[[], T_Result],
        project_state_pending: typing.Callable[[], T_Result],
        project_state_completed: typing.Callable[[], T_Result],
        project_state_failed: typing.Callable[[], T_Result],
        project_state_deleting: typing.Callable[[], T_Result],
        project_state_deleting_failed: typing.Callable[[], T_Result],
        project_state_deleted: typing.Callable[[], T_Result],
        project_state_not_found: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleCloudContentwarehouseV1ProjectStatusState.PROJECT_STATE_UNSPECIFIED:
            return project_state_unspecified()
        if self is GoogleCloudContentwarehouseV1ProjectStatusState.PROJECT_STATE_PENDING:
            return project_state_pending()
        if self is GoogleCloudContentwarehouseV1ProjectStatusState.PROJECT_STATE_COMPLETED:
            return project_state_completed()
        if self is GoogleCloudContentwarehouseV1ProjectStatusState.PROJECT_STATE_FAILED:
            return project_state_failed()
        if self is GoogleCloudContentwarehouseV1ProjectStatusState.PROJECT_STATE_DELETING:
            return project_state_deleting()
        if self is GoogleCloudContentwarehouseV1ProjectStatusState.PROJECT_STATE_DELETING_FAILED:
            return project_state_deleting_failed()
        if self is GoogleCloudContentwarehouseV1ProjectStatusState.PROJECT_STATE_DELETED:
            return project_state_deleted()
        if self is GoogleCloudContentwarehouseV1ProjectStatusState.PROJECT_STATE_NOT_FOUND:
            return project_state_not_found()
