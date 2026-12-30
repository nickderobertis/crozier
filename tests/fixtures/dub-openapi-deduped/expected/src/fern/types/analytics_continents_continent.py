

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AnalyticsContinentsContinent(enum.StrEnum):
    """
    The 2-letter ISO 3166-1 code representing the continent associated with the location of the user.
    """

    AF = "AF"
    AN = "AN"
    AS = "AS"
    EU = "EU"
    NA = "NA"
    OC = "OC"
    SA = "SA"

    def visit(
        self,
        af: typing.Callable[[], T_Result],
        an: typing.Callable[[], T_Result],
        as_: typing.Callable[[], T_Result],
        eu: typing.Callable[[], T_Result],
        na: typing.Callable[[], T_Result],
        oc: typing.Callable[[], T_Result],
        sa: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AnalyticsContinentsContinent.AF:
            return af()
        if self is AnalyticsContinentsContinent.AN:
            return an()
        if self is AnalyticsContinentsContinent.AS:
            return as_()
        if self is AnalyticsContinentsContinent.EU:
            return eu()
        if self is AnalyticsContinentsContinent.NA:
            return na()
        if self is AnalyticsContinentsContinent.OC:
            return oc()
        if self is AnalyticsContinentsContinent.SA:
            return sa()
