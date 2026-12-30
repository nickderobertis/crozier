

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ImageContentStarburstVersionGroupMinorVersion(enum.StrEnum):
    UNKNOWN_MINOR_VERSION = "UNKNOWN_MINOR_VERSION"
    V3ORIGINAL = "V3_ORIGINAL"
    V3ENET_EMULATED = "V3_ENET_EMULATED"
    V3FNET_EMULATED = "V3_FNET_EMULATED"
    V3STARBURST_LITE = "V3_STARBURST_LITE"
    V4ORIGINAL = "V4_ORIGINAL"
    V4STRETCH_RESIZE = "V4_STRETCH_RESIZE"
    VISUAL_V4ORIGINAL = "VISUAL_V4_ORIGINAL"
    V5ORIGINAL = "V5_ORIGINAL"
    V55ORIGINAL = "V5_5_ORIGINAL"
    V6ORIGINAL = "V6_ORIGINAL"
    EXP_ORIGINAL = "EXP_ORIGINAL"

    def visit(
        self,
        unknown_minor_version: typing.Callable[[], T_Result],
        v3original: typing.Callable[[], T_Result],
        v3enet_emulated: typing.Callable[[], T_Result],
        v3fnet_emulated: typing.Callable[[], T_Result],
        v3starburst_lite: typing.Callable[[], T_Result],
        v4original: typing.Callable[[], T_Result],
        v4stretch_resize: typing.Callable[[], T_Result],
        visual_v4original: typing.Callable[[], T_Result],
        v5original: typing.Callable[[], T_Result],
        v55original: typing.Callable[[], T_Result],
        v6original: typing.Callable[[], T_Result],
        exp_original: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ImageContentStarburstVersionGroupMinorVersion.UNKNOWN_MINOR_VERSION:
            return unknown_minor_version()
        if self is ImageContentStarburstVersionGroupMinorVersion.V3ORIGINAL:
            return v3original()
        if self is ImageContentStarburstVersionGroupMinorVersion.V3ENET_EMULATED:
            return v3enet_emulated()
        if self is ImageContentStarburstVersionGroupMinorVersion.V3FNET_EMULATED:
            return v3fnet_emulated()
        if self is ImageContentStarburstVersionGroupMinorVersion.V3STARBURST_LITE:
            return v3starburst_lite()
        if self is ImageContentStarburstVersionGroupMinorVersion.V4ORIGINAL:
            return v4original()
        if self is ImageContentStarburstVersionGroupMinorVersion.V4STRETCH_RESIZE:
            return v4stretch_resize()
        if self is ImageContentStarburstVersionGroupMinorVersion.VISUAL_V4ORIGINAL:
            return visual_v4original()
        if self is ImageContentStarburstVersionGroupMinorVersion.V5ORIGINAL:
            return v5original()
        if self is ImageContentStarburstVersionGroupMinorVersion.V55ORIGINAL:
            return v55original()
        if self is ImageContentStarburstVersionGroupMinorVersion.V6ORIGINAL:
            return v6original()
        if self is ImageContentStarburstVersionGroupMinorVersion.EXP_ORIGINAL:
            return exp_original()
