

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoContentSearchVisualFeaturesStarbustVersion(enum.StrEnum):
    UNKNOWN_VERSION = "UNKNOWN_VERSION"
    STARBURST_V1 = "STARBURST_V1"
    STARBURST_V2 = "STARBURST_V2"
    STARBURST_V3 = "STARBURST_V3"
    STARBURST_V4 = "STARBURST_V4"
    STARBURST_VISUAL_V4 = "STARBURST_VISUAL_V4"
    STARBURST_V5 = "STARBURST_V5"
    STARBURST_V55 = "STARBURST_V5_5"
    STARBURST_V6 = "STARBURST_V6"
    STARBURST_EXP = "STARBURST_EXP"

    def visit(
        self,
        unknown_version: typing.Callable[[], T_Result],
        starburst_v1: typing.Callable[[], T_Result],
        starburst_v2: typing.Callable[[], T_Result],
        starburst_v3: typing.Callable[[], T_Result],
        starburst_v4: typing.Callable[[], T_Result],
        starburst_visual_v4: typing.Callable[[], T_Result],
        starburst_v5: typing.Callable[[], T_Result],
        starburst_v55: typing.Callable[[], T_Result],
        starburst_v6: typing.Callable[[], T_Result],
        starburst_exp: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoContentSearchVisualFeaturesStarbustVersion.UNKNOWN_VERSION:
            return unknown_version()
        if self is VideoContentSearchVisualFeaturesStarbustVersion.STARBURST_V1:
            return starburst_v1()
        if self is VideoContentSearchVisualFeaturesStarbustVersion.STARBURST_V2:
            return starburst_v2()
        if self is VideoContentSearchVisualFeaturesStarbustVersion.STARBURST_V3:
            return starburst_v3()
        if self is VideoContentSearchVisualFeaturesStarbustVersion.STARBURST_V4:
            return starburst_v4()
        if self is VideoContentSearchVisualFeaturesStarbustVersion.STARBURST_VISUAL_V4:
            return starburst_visual_v4()
        if self is VideoContentSearchVisualFeaturesStarbustVersion.STARBURST_V5:
            return starburst_v5()
        if self is VideoContentSearchVisualFeaturesStarbustVersion.STARBURST_V55:
            return starburst_v55()
        if self is VideoContentSearchVisualFeaturesStarbustVersion.STARBURST_V6:
            return starburst_v6()
        if self is VideoContentSearchVisualFeaturesStarbustVersion.STARBURST_EXP:
            return starburst_exp()
