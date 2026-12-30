

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QualityTravelGoodSitesDataType(enum.StrEnum):
    NOT_GOOD = "NOT_GOOD"
    LOCAL_OKAY = "LOCAL_OKAY"
    OKAY = "OKAY"
    GOOD = "GOOD"
    OFFICIAL = "OFFICIAL"
    NUM_TYPES = "NUM_TYPES"

    def visit(
        self,
        not_good: typing.Callable[[], T_Result],
        local_okay: typing.Callable[[], T_Result],
        okay: typing.Callable[[], T_Result],
        good: typing.Callable[[], T_Result],
        official: typing.Callable[[], T_Result],
        num_types: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is QualityTravelGoodSitesDataType.NOT_GOOD:
            return not_good()
        if self is QualityTravelGoodSitesDataType.LOCAL_OKAY:
            return local_okay()
        if self is QualityTravelGoodSitesDataType.OKAY:
            return okay()
        if self is QualityTravelGoodSitesDataType.GOOD:
            return good()
        if self is QualityTravelGoodSitesDataType.OFFICIAL:
            return official()
        if self is QualityTravelGoodSitesDataType.NUM_TYPES:
            return num_types()
