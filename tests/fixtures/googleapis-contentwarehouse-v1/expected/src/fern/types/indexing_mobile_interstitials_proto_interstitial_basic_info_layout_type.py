

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IndexingMobileInterstitialsProtoInterstitialBasicInfoLayoutType(enum.StrEnum):
    INTERSTITIAL_LAYOUT_TYPE_UNSPECIFIED = "INTERSTITIAL_LAYOUT_TYPE_UNSPECIFIED"
    OVERLAY = "OVERLAY"
    SCROLLABLE = "SCROLLABLE"
    STANDALONE = "STANDALONE"
    DENSITY = "DENSITY"

    def visit(
        self,
        interstitial_layout_type_unspecified: typing.Callable[[], T_Result],
        overlay: typing.Callable[[], T_Result],
        scrollable: typing.Callable[[], T_Result],
        standalone: typing.Callable[[], T_Result],
        density: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IndexingMobileInterstitialsProtoInterstitialBasicInfoLayoutType.INTERSTITIAL_LAYOUT_TYPE_UNSPECIFIED:
            return interstitial_layout_type_unspecified()
        if self is IndexingMobileInterstitialsProtoInterstitialBasicInfoLayoutType.OVERLAY:
            return overlay()
        if self is IndexingMobileInterstitialsProtoInterstitialBasicInfoLayoutType.SCROLLABLE:
            return scrollable()
        if self is IndexingMobileInterstitialsProtoInterstitialBasicInfoLayoutType.STANDALONE:
            return standalone()
        if self is IndexingMobileInterstitialsProtoInterstitialBasicInfoLayoutType.DENSITY:
            return density()
