

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PublicationOperationRecordOperation(enum.StrEnum):
    PUBLISH = "publish"
    PAUSE = "pause"
    RESUME = "resume"
    ROLLBACK = "rollback"
    UNPUBLISH = "unpublish"

    def visit(
        self,
        publish: typing.Callable[[], T_Result],
        pause: typing.Callable[[], T_Result],
        resume: typing.Callable[[], T_Result],
        rollback: typing.Callable[[], T_Result],
        unpublish: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PublicationOperationRecordOperation.PUBLISH:
            return publish()
        if self is PublicationOperationRecordOperation.PAUSE:
            return pause()
        if self is PublicationOperationRecordOperation.RESUME:
            return resume()
        if self is PublicationOperationRecordOperation.ROLLBACK:
            return rollback()
        if self is PublicationOperationRecordOperation.UNPUBLISH:
            return unpublish()
