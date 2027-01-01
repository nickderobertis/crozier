

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TaskBoardStatusDefinitionStatus(enum.StrEnum):
    DOCUMENTS = "documents"
    NOT_STARTED = "not_started"
    ACTIVE = "active"
    REVIEW = "review"
    DONE = "done"
    CLOSED = "closed"

    def visit(
        self,
        documents: typing.Callable[[], T_Result],
        not_started: typing.Callable[[], T_Result],
        active: typing.Callable[[], T_Result],
        review: typing.Callable[[], T_Result],
        done: typing.Callable[[], T_Result],
        closed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TaskBoardStatusDefinitionStatus.DOCUMENTS:
            return documents()
        if self is TaskBoardStatusDefinitionStatus.NOT_STARTED:
            return not_started()
        if self is TaskBoardStatusDefinitionStatus.ACTIVE:
            return active()
        if self is TaskBoardStatusDefinitionStatus.REVIEW:
            return review()
        if self is TaskBoardStatusDefinitionStatus.DONE:
            return done()
        if self is TaskBoardStatusDefinitionStatus.CLOSED:
            return closed()
