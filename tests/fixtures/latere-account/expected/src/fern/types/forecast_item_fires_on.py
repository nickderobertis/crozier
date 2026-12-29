

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ForecastItemFiresOn(enum.StrEnum):
    """
    How it runs: on a schedule, when an event arrives, once at a time, as a follow-up does, or once at each time of a list it was given.
    """

    SCHEDULE = "schedule"
    EVENT = "event"
    AT = "at"
    TIMES = "times"

    def visit(
        self,
        schedule: typing.Callable[[], T_Result],
        event: typing.Callable[[], T_Result],
        at: typing.Callable[[], T_Result],
        times: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ForecastItemFiresOn.SCHEDULE:
            return schedule()
        if self is ForecastItemFiresOn.EVENT:
            return event()
        if self is ForecastItemFiresOn.AT:
            return at()
        if self is ForecastItemFiresOn.TIMES:
            return times()
