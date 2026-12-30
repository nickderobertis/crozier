

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiSupportedFeaturesLottieAnimationSupport(enum.StrEnum):
    """
    Whether the client supports the Lottie animation library for the broadcast feature.
    """

    LOTTIE_ANIMATION_UNKNOWN = "LOTTIE_ANIMATION_UNKNOWN"
    LOTTIE_ANIMATION_NOT_SUPPORTED = "LOTTIE_ANIMATION_NOT_SUPPORTED"
    LOTTIE_ANIMATION_SUPPORTED = "LOTTIE_ANIMATION_SUPPORTED"

    def visit(
        self,
        lottie_animation_unknown: typing.Callable[[], T_Result],
        lottie_animation_not_supported: typing.Callable[[], T_Result],
        lottie_animation_supported: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiSupportedFeaturesLottieAnimationSupport.LOTTIE_ANIMATION_UNKNOWN:
            return lottie_animation_unknown()
        if self is AssistantApiSupportedFeaturesLottieAnimationSupport.LOTTIE_ANIMATION_NOT_SUPPORTED:
            return lottie_animation_not_supported()
        if self is AssistantApiSupportedFeaturesLottieAnimationSupport.LOTTIE_ANIMATION_SUPPORTED:
            return lottie_animation_supported()
