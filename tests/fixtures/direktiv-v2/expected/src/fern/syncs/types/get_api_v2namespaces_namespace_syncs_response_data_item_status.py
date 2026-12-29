

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiV2NamespacesNamespaceSyncsResponseDataItemStatus(enum.StrEnum):
    """
    string that indicate the status of the sync process
    """

    COMPLETE = "complete"
    PENDING = "pending"
    EXECUTING = "executing"
    FAILED = "failed"

    def visit(
        self,
        complete: typing.Callable[[], T_Result],
        pending: typing.Callable[[], T_Result],
        executing: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetApiV2NamespacesNamespaceSyncsResponseDataItemStatus.COMPLETE:
            return complete()
        if self is GetApiV2NamespacesNamespaceSyncsResponseDataItemStatus.PENDING:
            return pending()
        if self is GetApiV2NamespacesNamespaceSyncsResponseDataItemStatus.EXECUTING:
            return executing()
        if self is GetApiV2NamespacesNamespaceSyncsResponseDataItemStatus.FAILED:
            return failed()
