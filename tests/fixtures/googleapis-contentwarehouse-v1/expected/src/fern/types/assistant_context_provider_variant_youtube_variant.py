

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantContextProviderVariantYoutubeVariant(enum.StrEnum):
    UNSPECIFIED_YOUTUBE_VARIANT = "UNSPECIFIED_YOUTUBE_VARIANT"
    YOUTUBE_MAIN = "YOUTUBE_MAIN"
    YOUTUBE_MUSIC = "YOUTUBE_MUSIC"
    YOUTUBE_GO = "YOUTUBE_GO"

    def visit(
        self,
        unspecified_youtube_variant: typing.Callable[[], T_Result],
        youtube_main: typing.Callable[[], T_Result],
        youtube_music: typing.Callable[[], T_Result],
        youtube_go: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantContextProviderVariantYoutubeVariant.UNSPECIFIED_YOUTUBE_VARIANT:
            return unspecified_youtube_variant()
        if self is AssistantContextProviderVariantYoutubeVariant.YOUTUBE_MAIN:
            return youtube_main()
        if self is AssistantContextProviderVariantYoutubeVariant.YOUTUBE_MUSIC:
            return youtube_music()
        if self is AssistantContextProviderVariantYoutubeVariant.YOUTUBE_GO:
            return youtube_go()
