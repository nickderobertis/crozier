

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostApiV2NamespacesNamespaceSyncsResponseDataStatus(enum.StrEnum):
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
        if self is PostApiV2NamespacesNamespaceSyncsResponseDataStatus.COMPLETE:
            return complete()
        if self is PostApiV2NamespacesNamespaceSyncsResponseDataStatus.PENDING:
            return pending()
        if self is PostApiV2NamespacesNamespaceSyncsResponseDataStatus.EXECUTING:
            return executing()
        if self is PostApiV2NamespacesNamespaceSyncsResponseDataStatus.FAILED:
            return failed()
