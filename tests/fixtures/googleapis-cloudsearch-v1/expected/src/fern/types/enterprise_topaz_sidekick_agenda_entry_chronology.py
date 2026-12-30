

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EnterpriseTopazSidekickAgendaEntryChronology(enum.StrEnum):
    """
    The chronology from the present.
    """

    STALE = "STALE"
    ALL_DAY = "ALL_DAY"
    PAST = "PAST"
    RECENTLY_PAST = "RECENTLY_PAST"
    PRESENT = "PRESENT"
    NEAR_FUTURE = "NEAR_FUTURE"
    FUTURE = "FUTURE"

    def visit(
        self,
        stale: typing.Callable[[], T_Result],
        all_day: typing.Callable[[], T_Result],
        past: typing.Callable[[], T_Result],
        recently_past: typing.Callable[[], T_Result],
        present: typing.Callable[[], T_Result],
        near_future: typing.Callable[[], T_Result],
        future: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EnterpriseTopazSidekickAgendaEntryChronology.STALE:
            return stale()
        if self is EnterpriseTopazSidekickAgendaEntryChronology.ALL_DAY:
            return all_day()
        if self is EnterpriseTopazSidekickAgendaEntryChronology.PAST:
            return past()
        if self is EnterpriseTopazSidekickAgendaEntryChronology.RECENTLY_PAST:
            return recently_past()
        if self is EnterpriseTopazSidekickAgendaEntryChronology.PRESENT:
            return present()
        if self is EnterpriseTopazSidekickAgendaEntryChronology.NEAR_FUTURE:
            return near_future()
        if self is EnterpriseTopazSidekickAgendaEntryChronology.FUTURE:
            return future()
