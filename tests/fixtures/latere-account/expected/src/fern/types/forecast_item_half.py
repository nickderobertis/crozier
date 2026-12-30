

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ForecastItemHalf(enum.StrEnum):
    """
    Where its runs are billed: `person_led` for a follow-up, or a trigger continuing one conversation, in a conversation the person started, whose runs their own average already holds.
    """

    PERSON_LED = "person_led"
    PROACTIVE = "proactive"

    def visit(self, person_led: typing.Callable[[], T_Result], proactive: typing.Callable[[], T_Result]) -> T_Result:
        if self is ForecastItemHalf.PERSON_LED:
            return person_led()
        if self is ForecastItemHalf.PROACTIVE:
            return proactive()
