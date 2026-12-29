

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiV2NamespacesNamespaceLogsResponseDataItemWorkflowStatus(enum.StrEnum):
    ERROR = "error"
    UNKNOWN = "unknown"
    RUNNING = "running"
    FAILED = "failed"
    COMPLETED = "completed"

    def visit(
        self,
        error: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
        running: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetApiV2NamespacesNamespaceLogsResponseDataItemWorkflowStatus.ERROR:
            return error()
        if self is GetApiV2NamespacesNamespaceLogsResponseDataItemWorkflowStatus.UNKNOWN:
            return unknown()
        if self is GetApiV2NamespacesNamespaceLogsResponseDataItemWorkflowStatus.RUNNING:
            return running()
        if self is GetApiV2NamespacesNamespaceLogsResponseDataItemWorkflowStatus.FAILED:
            return failed()
        if self is GetApiV2NamespacesNamespaceLogsResponseDataItemWorkflowStatus.COMPLETED:
            return completed()
