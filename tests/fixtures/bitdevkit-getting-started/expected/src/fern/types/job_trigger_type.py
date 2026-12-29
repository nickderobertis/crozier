

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class JobTriggerType(enum.StrEnum):
    MANUAL = "Manual"
    ONE_TIME = "OneTime"
    DELAYED = "Delayed"
    STARTUP_DELAY = "StartupDelay"
    CRON = "Cron"
    CALENDAR = "Calendar"
    EVENT = "Event"
    CUSTOM = "Custom"

    def visit(
        self,
        manual: typing.Callable[[], T_Result],
        one_time: typing.Callable[[], T_Result],
        delayed: typing.Callable[[], T_Result],
        startup_delay: typing.Callable[[], T_Result],
        cron: typing.Callable[[], T_Result],
        calendar: typing.Callable[[], T_Result],
        event: typing.Callable[[], T_Result],
        custom: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is JobTriggerType.MANUAL:
            return manual()
        if self is JobTriggerType.ONE_TIME:
            return one_time()
        if self is JobTriggerType.DELAYED:
            return delayed()
        if self is JobTriggerType.STARTUP_DELAY:
            return startup_delay()
        if self is JobTriggerType.CRON:
            return cron()
        if self is JobTriggerType.CALENDAR:
            return calendar()
        if self is JobTriggerType.EVENT:
            return event()
        if self is JobTriggerType.CUSTOM:
            return custom()
