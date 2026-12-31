

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UpdateScheduleUpdateScheduleWildfireRecurringEvery15MinsEvery15MinsAction(enum.StrEnum):
    DOWNLOAD_ONLY = "download-only"
    DOWNLOAD_AND_INSTALL = "download-and-install"

    def visit(
        self, download_only: typing.Callable[[], T_Result], download_and_install: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is UpdateScheduleUpdateScheduleWildfireRecurringEvery15MinsEvery15MinsAction.DOWNLOAD_ONLY:
            return download_only()
        if self is UpdateScheduleUpdateScheduleWildfireRecurringEvery15MinsEvery15MinsAction.DOWNLOAD_AND_INSTALL:
            return download_and_install()
