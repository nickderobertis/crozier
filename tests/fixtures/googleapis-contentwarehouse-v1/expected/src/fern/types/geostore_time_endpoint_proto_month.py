

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreTimeEndpointProtoMonth(enum.StrEnum):
    JANUARY = "JANUARY"
    FEBRUARY = "FEBRUARY"
    MARCH = "MARCH"
    APRIL = "APRIL"
    MAY = "MAY"
    JUNE = "JUNE"
    JULY = "JULY"
    AUGUST = "AUGUST"
    SEPTEMBER = "SEPTEMBER"
    OCTOBER = "OCTOBER"
    NOVEMBER = "NOVEMBER"
    DECEMBER = "DECEMBER"
    NEXT_JANUARY = "NEXT_JANUARY"

    def visit(
        self,
        january: typing.Callable[[], T_Result],
        february: typing.Callable[[], T_Result],
        march: typing.Callable[[], T_Result],
        april: typing.Callable[[], T_Result],
        may: typing.Callable[[], T_Result],
        june: typing.Callable[[], T_Result],
        july: typing.Callable[[], T_Result],
        august: typing.Callable[[], T_Result],
        september: typing.Callable[[], T_Result],
        october: typing.Callable[[], T_Result],
        november: typing.Callable[[], T_Result],
        december: typing.Callable[[], T_Result],
        next_january: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreTimeEndpointProtoMonth.JANUARY:
            return january()
        if self is GeostoreTimeEndpointProtoMonth.FEBRUARY:
            return february()
        if self is GeostoreTimeEndpointProtoMonth.MARCH:
            return march()
        if self is GeostoreTimeEndpointProtoMonth.APRIL:
            return april()
        if self is GeostoreTimeEndpointProtoMonth.MAY:
            return may()
        if self is GeostoreTimeEndpointProtoMonth.JUNE:
            return june()
        if self is GeostoreTimeEndpointProtoMonth.JULY:
            return july()
        if self is GeostoreTimeEndpointProtoMonth.AUGUST:
            return august()
        if self is GeostoreTimeEndpointProtoMonth.SEPTEMBER:
            return september()
        if self is GeostoreTimeEndpointProtoMonth.OCTOBER:
            return october()
        if self is GeostoreTimeEndpointProtoMonth.NOVEMBER:
            return november()
        if self is GeostoreTimeEndpointProtoMonth.DECEMBER:
            return december()
        if self is GeostoreTimeEndpointProtoMonth.NEXT_JANUARY:
            return next_january()
