

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DrishtiCompressedFeatureFeatureName(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    STARBURST_V4 = "STARBURST_V4"
    RESNETISH_V3 = "RESNETISH_V3"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        starburst_v4: typing.Callable[[], T_Result],
        resnetish_v3: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DrishtiCompressedFeatureFeatureName.UNKNOWN:
            return unknown()
        if self is DrishtiCompressedFeatureFeatureName.STARBURST_V4:
            return starburst_v4()
        if self is DrishtiCompressedFeatureFeatureName.RESNETISH_V3:
            return resnetish_v3()
