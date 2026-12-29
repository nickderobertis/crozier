

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventTaskUpdatedPropertiesKind(enum.StrEnum):
    STARTED = "started"
    UNSTARTED = "unstarted"
    BLOCKED = "blocked"
    UNBLOCKED = "unblocked"
    DONE = "done"
    ABANDONED = "abandoned"
    RENAMED = "renamed"

    def visit(
        self,
        started: typing.Callable[[], T_Result],
        unstarted: typing.Callable[[], T_Result],
        blocked: typing.Callable[[], T_Result],
        unblocked: typing.Callable[[], T_Result],
        done: typing.Callable[[], T_Result],
        abandoned: typing.Callable[[], T_Result],
        renamed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EventTaskUpdatedPropertiesKind.STARTED:
            return started()
        if self is EventTaskUpdatedPropertiesKind.UNSTARTED:
            return unstarted()
        if self is EventTaskUpdatedPropertiesKind.BLOCKED:
            return blocked()
        if self is EventTaskUpdatedPropertiesKind.UNBLOCKED:
            return unblocked()
        if self is EventTaskUpdatedPropertiesKind.DONE:
            return done()
        if self is EventTaskUpdatedPropertiesKind.ABANDONED:
            return abandoned()
        if self is EventTaskUpdatedPropertiesKind.RENAMED:
            return renamed()
