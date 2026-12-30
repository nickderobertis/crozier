

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ContinentCode(enum.StrEnum):
    """
    The continent to retrieve analytics for.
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
        if self is ContinentCode.AF:
            return af()
        if self is ContinentCode.AN:
            return an()
        if self is ContinentCode.AS:
            return as_()
        if self is ContinentCode.EU:
            return eu()
        if self is ContinentCode.NA:
            return na()
        if self is ContinentCode.OC:
            return oc()
        if self is ContinentCode.SA:
            return sa()
