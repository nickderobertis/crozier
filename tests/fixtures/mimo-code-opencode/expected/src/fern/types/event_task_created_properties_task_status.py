

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventTaskCreatedPropertiesTaskStatus(enum.StrEnum):
    OPEN = "open"
    IN_PROGRESS = "in_progress"
    BLOCKED = "blocked"
    DONE = "done"
    ABANDONED = "abandoned"

    def visit(
        self,
        open: typing.Callable[[], T_Result],
        in_progress: typing.Callable[[], T_Result],
        blocked: typing.Callable[[], T_Result],
        done: typing.Callable[[], T_Result],
        abandoned: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EventTaskCreatedPropertiesTaskStatus.OPEN:
            return open()
        if self is EventTaskCreatedPropertiesTaskStatus.IN_PROGRESS:
            return in_progress()
        if self is EventTaskCreatedPropertiesTaskStatus.BLOCKED:
            return blocked()
        if self is EventTaskCreatedPropertiesTaskStatus.DONE:
            return done()
        if self is EventTaskCreatedPropertiesTaskStatus.ABANDONED:
            return abandoned()
