

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ParticipantsTimeFrame(enum.StrEnum):
    """
    Time frame applicable for the participant.
    """

    ALL = "all"
    WEEKDAYS = "weekdays"
    WEEKENDS = "weekends"

    def visit(
        self,
        all_: typing.Callable[[], T_Result],
        weekdays: typing.Callable[[], T_Result],
        weekends: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ParticipantsTimeFrame.ALL:
            return all_()
        if self is ParticipantsTimeFrame.WEEKDAYS:
            return weekdays()
        if self is ParticipantsTimeFrame.WEEKENDS:
            return weekends()
