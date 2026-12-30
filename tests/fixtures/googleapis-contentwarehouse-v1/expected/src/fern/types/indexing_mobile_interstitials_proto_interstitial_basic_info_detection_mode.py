

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IndexingMobileInterstitialsProtoInterstitialBasicInfoDetectionMode(enum.StrEnum):
    NORMAL = "NORMAL"
    DELAYED = "DELAYED"
    AFTER_SCROLL = "AFTER_SCROLL"

    def visit(
        self,
        normal: typing.Callable[[], T_Result],
        delayed: typing.Callable[[], T_Result],
        after_scroll: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IndexingMobileInterstitialsProtoInterstitialBasicInfoDetectionMode.NORMAL:
            return normal()
        if self is IndexingMobileInterstitialsProtoInterstitialBasicInfoDetectionMode.DELAYED:
            return delayed()
        if self is IndexingMobileInterstitialsProtoInterstitialBasicInfoDetectionMode.AFTER_SCROLL:
            return after_scroll()
