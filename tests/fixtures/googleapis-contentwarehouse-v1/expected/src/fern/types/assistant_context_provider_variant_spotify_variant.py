

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantContextProviderVariantSpotifyVariant(enum.StrEnum):
    UNSPECIFIED_SPOTIFY_VARIANT = "UNSPECIFIED_SPOTIFY_VARIANT"
    SPOTIFY_MAIN = "SPOTIFY_MAIN"
    SPOTIFY_LITE = "SPOTIFY_LITE"

    def visit(
        self,
        unspecified_spotify_variant: typing.Callable[[], T_Result],
        spotify_main: typing.Callable[[], T_Result],
        spotify_lite: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantContextProviderVariantSpotifyVariant.UNSPECIFIED_SPOTIFY_VARIANT:
            return unspecified_spotify_variant()
        if self is AssistantContextProviderVariantSpotifyVariant.SPOTIFY_MAIN:
            return spotify_main()
        if self is AssistantContextProviderVariantSpotifyVariant.SPOTIFY_LITE:
            return spotify_lite()
