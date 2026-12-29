

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QualityTravelGoodSitesDataI18NType(enum.StrEnum):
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
        if self is QualityTravelGoodSitesDataI18NType.NOT_GOOD:
            return not_good()
        if self is QualityTravelGoodSitesDataI18NType.LOCAL_OKAY:
            return local_okay()
        if self is QualityTravelGoodSitesDataI18NType.OKAY:
            return okay()
        if self is QualityTravelGoodSitesDataI18NType.GOOD:
            return good()
        if self is QualityTravelGoodSitesDataI18NType.OFFICIAL:
            return official()
        if self is QualityTravelGoodSitesDataI18NType.NUM_TYPES:
            return num_types()
