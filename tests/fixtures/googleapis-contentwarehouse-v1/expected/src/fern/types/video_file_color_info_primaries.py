

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoFileColorInfoPrimaries(enum.StrEnum):
    COLOR_PRIMARIES_BT709 = "COLOR_PRIMARIES_BT709"
    COLOR_PRIMARIES_UNSPECIFIED = "COLOR_PRIMARIES_UNSPECIFIED"
    COLOR_PRIMARIES_BT470M = "COLOR_PRIMARIES_BT470M"
    COLOR_PRIMARIES_BT470BG = "COLOR_PRIMARIES_BT470BG"
    COLOR_PRIMARIES_SMPTE170M = "COLOR_PRIMARIES_SMPTE170M"
    COLOR_PRIMARIES_SMPTE240M = "COLOR_PRIMARIES_SMPTE240M"
    COLOR_PRIMARIES_FILM = "COLOR_PRIMARIES_FILM"
    COLOR_PRIMARIES_BT2020 = "COLOR_PRIMARIES_BT2020"
    COLOR_PRIMARIES_SMPTEST4281 = "COLOR_PRIMARIES_SMPTEST428_1"
    COLOR_PRIMARIES_SMPTE431 = "COLOR_PRIMARIES_SMPTE431"
    COLOR_PRIMARIES_SMPTE432 = "COLOR_PRIMARIES_SMPTE432"
    COLOR_PRIMARIES_JEDEC_P22 = "COLOR_PRIMARIES_JEDEC_P22"

    def visit(
        self,
        color_primaries_bt709: typing.Callable[[], T_Result],
        color_primaries_unspecified: typing.Callable[[], T_Result],
        color_primaries_bt470m: typing.Callable[[], T_Result],
        color_primaries_bt470bg: typing.Callable[[], T_Result],
        color_primaries_smpte170m: typing.Callable[[], T_Result],
        color_primaries_smpte240m: typing.Callable[[], T_Result],
        color_primaries_film: typing.Callable[[], T_Result],
        color_primaries_bt2020: typing.Callable[[], T_Result],
        color_primaries_smptest4281: typing.Callable[[], T_Result],
        color_primaries_smpte431: typing.Callable[[], T_Result],
        color_primaries_smpte432: typing.Callable[[], T_Result],
        color_primaries_jedec_p22: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoFileColorInfoPrimaries.COLOR_PRIMARIES_BT709:
            return color_primaries_bt709()
        if self is VideoFileColorInfoPrimaries.COLOR_PRIMARIES_UNSPECIFIED:
            return color_primaries_unspecified()
        if self is VideoFileColorInfoPrimaries.COLOR_PRIMARIES_BT470M:
            return color_primaries_bt470m()
        if self is VideoFileColorInfoPrimaries.COLOR_PRIMARIES_BT470BG:
            return color_primaries_bt470bg()
        if self is VideoFileColorInfoPrimaries.COLOR_PRIMARIES_SMPTE170M:
            return color_primaries_smpte170m()
        if self is VideoFileColorInfoPrimaries.COLOR_PRIMARIES_SMPTE240M:
            return color_primaries_smpte240m()
        if self is VideoFileColorInfoPrimaries.COLOR_PRIMARIES_FILM:
            return color_primaries_film()
        if self is VideoFileColorInfoPrimaries.COLOR_PRIMARIES_BT2020:
            return color_primaries_bt2020()
        if self is VideoFileColorInfoPrimaries.COLOR_PRIMARIES_SMPTEST4281:
            return color_primaries_smptest4281()
        if self is VideoFileColorInfoPrimaries.COLOR_PRIMARIES_SMPTE431:
            return color_primaries_smpte431()
        if self is VideoFileColorInfoPrimaries.COLOR_PRIMARIES_SMPTE432:
            return color_primaries_smpte432()
        if self is VideoFileColorInfoPrimaries.COLOR_PRIMARIES_JEDEC_P22:
            return color_primaries_jedec_p22()
