

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QualityDialogManagerLocalResultFeatureType(enum.StrEnum):
    UNKNOWN_TYPE = "UNKNOWN_TYPE"
    ESTABLISHMENT = "ESTABLISHMENT"
    GEOCODE_ADDRESS = "GEOCODE_ADDRESS"
    GEOCODE_INTERSECTION = "GEOCODE_INTERSECTION"
    GEOCODE_ROUTE = "GEOCODE_ROUTE"

    def visit(
        self,
        unknown_type: typing.Callable[[], T_Result],
        establishment: typing.Callable[[], T_Result],
        geocode_address: typing.Callable[[], T_Result],
        geocode_intersection: typing.Callable[[], T_Result],
        geocode_route: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is QualityDialogManagerLocalResultFeatureType.UNKNOWN_TYPE:
            return unknown_type()
        if self is QualityDialogManagerLocalResultFeatureType.ESTABLISHMENT:
            return establishment()
        if self is QualityDialogManagerLocalResultFeatureType.GEOCODE_ADDRESS:
            return geocode_address()
        if self is QualityDialogManagerLocalResultFeatureType.GEOCODE_INTERSECTION:
            return geocode_intersection()
        if self is QualityDialogManagerLocalResultFeatureType.GEOCODE_ROUTE:
            return geocode_route()
