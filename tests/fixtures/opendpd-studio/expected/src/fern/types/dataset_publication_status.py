

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DatasetPublicationStatus(enum.StrEnum):
    PREPARED = "prepared"
    QUEUED = "queued"
    BRANCH = "branch"
    PUSH = "push"
    PULL_REQUEST = "pull_request"
    SUBMITTED = "submitted"
    FAILED = "failed"
    INTERRUPTED = "interrupted"

    def visit(
        self,
        prepared: typing.Callable[[], T_Result],
        queued: typing.Callable[[], T_Result],
        branch: typing.Callable[[], T_Result],
        push: typing.Callable[[], T_Result],
        pull_request: typing.Callable[[], T_Result],
        submitted: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        interrupted: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DatasetPublicationStatus.PREPARED:
            return prepared()
        if self is DatasetPublicationStatus.QUEUED:
            return queued()
        if self is DatasetPublicationStatus.BRANCH:
            return branch()
        if self is DatasetPublicationStatus.PUSH:
            return push()
        if self is DatasetPublicationStatus.PULL_REQUEST:
            return pull_request()
        if self is DatasetPublicationStatus.SUBMITTED:
            return submitted()
        if self is DatasetPublicationStatus.FAILED:
            return failed()
        if self is DatasetPublicationStatus.INTERRUPTED:
            return interrupted()
