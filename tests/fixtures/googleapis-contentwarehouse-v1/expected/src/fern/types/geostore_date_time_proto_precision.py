

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreDateTimeProtoPrecision(enum.StrEnum):
    """
    This attribute describes the precision of the date and time. It would be unusual for a data provider to provide a precision along with their date. It is more likely that the precision of a date will be inferred from the date format. For example "19th century" is likely to be correct to the century, while "1800" is probably correct to the year. The precision should be semantically interpreted as a cast, so a DateTimeProto object with a seconds value corresponding to 2018-03-28 18:40:00 UTC and a precision of MONTH should be interpreted as "March 2018". The enums above are only some of the possible precision levels for dates and times. Clients may wish to add more precision enums in the future. However, these enums must be ordered by decreasing duration. Clients should be able to write date formatting code that looks like this: if (datetime.precision() <= DateTimeProto::PRECISION_CENTURY) { date = FormatCenturyDate(proto.seconds()); } else if (proto.precision() <= case DateTimeProto::PRECISION_DECADE) { date = FormatDecadeDate(proto.seconds()); } else { ... } See geostore/base/public/datetime.h for date formatting utility functions.
    """

    PRECISION_CENTURY = "PRECISION_CENTURY"
    PRECISION_DECADE = "PRECISION_DECADE"
    PRECISION_YEAR = "PRECISION_YEAR"
    PRECISION_MONTH = "PRECISION_MONTH"
    PRECISION_DAY = "PRECISION_DAY"
    PRECISION_HOUR = "PRECISION_HOUR"
    PRECISION_MINUTE = "PRECISION_MINUTE"
    PRECISION_SECOND = "PRECISION_SECOND"

    def visit(
        self,
        precision_century: typing.Callable[[], T_Result],
        precision_decade: typing.Callable[[], T_Result],
        precision_year: typing.Callable[[], T_Result],
        precision_month: typing.Callable[[], T_Result],
        precision_day: typing.Callable[[], T_Result],
        precision_hour: typing.Callable[[], T_Result],
        precision_minute: typing.Callable[[], T_Result],
        precision_second: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreDateTimeProtoPrecision.PRECISION_CENTURY:
            return precision_century()
        if self is GeostoreDateTimeProtoPrecision.PRECISION_DECADE:
            return precision_decade()
        if self is GeostoreDateTimeProtoPrecision.PRECISION_YEAR:
            return precision_year()
        if self is GeostoreDateTimeProtoPrecision.PRECISION_MONTH:
            return precision_month()
        if self is GeostoreDateTimeProtoPrecision.PRECISION_DAY:
            return precision_day()
        if self is GeostoreDateTimeProtoPrecision.PRECISION_HOUR:
            return precision_hour()
        if self is GeostoreDateTimeProtoPrecision.PRECISION_MINUTE:
            return precision_minute()
        if self is GeostoreDateTimeProtoPrecision.PRECISION_SECOND:
            return precision_second()
