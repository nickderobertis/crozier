

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ZoneOffsetTransitionRuleDayOfWeek(enum.StrEnum):
    """
    ~
    """

    MONDAY = "MONDAY"
    TUESDAY = "TUESDAY"
    WEDNESDAY = "WEDNESDAY"
    THURSDAY = "THURSDAY"
    FRIDAY = "FRIDAY"
    SATURDAY = "SATURDAY"
    SUNDAY = "SUNDAY"

    def visit(
        self,
        monday: typing.Callable[[], T_Result],
        tuesday: typing.Callable[[], T_Result],
        wednesday: typing.Callable[[], T_Result],
        thursday: typing.Callable[[], T_Result],
        friday: typing.Callable[[], T_Result],
        saturday: typing.Callable[[], T_Result],
        sunday: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ZoneOffsetTransitionRuleDayOfWeek.MONDAY:
            return monday()
        if self is ZoneOffsetTransitionRuleDayOfWeek.TUESDAY:
            return tuesday()
        if self is ZoneOffsetTransitionRuleDayOfWeek.WEDNESDAY:
            return wednesday()
        if self is ZoneOffsetTransitionRuleDayOfWeek.THURSDAY:
            return thursday()
        if self is ZoneOffsetTransitionRuleDayOfWeek.FRIDAY:
            return friday()
        if self is ZoneOffsetTransitionRuleDayOfWeek.SATURDAY:
            return saturday()
        if self is ZoneOffsetTransitionRuleDayOfWeek.SUNDAY:
            return sunday()
