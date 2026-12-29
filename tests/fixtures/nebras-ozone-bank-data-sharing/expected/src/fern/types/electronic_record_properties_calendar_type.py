

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ElectronicRecordPropertiesCalendarType(enum.StrEnum):
    """
    The type of calendar used for the date of issuance and date of expiry in the document evidence
    Allowable values:
    "Islamic Calendar"
    "Gregorian Calendar"
    Both calendars must follow YYYY-MM-DD
    """

    ISLAMIC_CALENDAR = "IslamicCalendar"
    GREGORIAN_CALENDAR = "GregorianCalendar"

    def visit(
        self, islamic_calendar: typing.Callable[[], T_Result], gregorian_calendar: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is ElectronicRecordPropertiesCalendarType.ISLAMIC_CALENDAR:
            return islamic_calendar()
        if self is ElectronicRecordPropertiesCalendarType.GREGORIAN_CALENDAR:
            return gregorian_calendar()
