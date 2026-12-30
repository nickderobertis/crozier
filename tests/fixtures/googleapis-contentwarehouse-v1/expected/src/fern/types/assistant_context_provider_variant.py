

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_context_provider_variant_empty_mid_variant import AssistantContextProviderVariantEmptyMidVariant
from .assistant_context_provider_variant_spotify_variant import AssistantContextProviderVariantSpotifyVariant
from .assistant_context_provider_variant_youtube_variant import AssistantContextProviderVariantYoutubeVariant


class AssistantContextProviderVariant(UniversalBaseModel):
    """
    Note: As of May 2021, multiple providers use the same mids (e.g. YouTube Main, YouTube Go, and YouTube Music all have the same mids). However, quite often we end up using surface specific identifiers (e.g. Android package names, iOS bundle identifiers, etc.) to differentiate amongst them. This field allows us to move away from surface specific identifiers towards a surface-agnostic enum representing the same information.
    """

    empty_mid_variant: typing_extensions.Annotated[
        typing.Optional[AssistantContextProviderVariantEmptyMidVariant],
        FieldMetadata(alias="emptyMidVariant"),
        pydantic.Field(alias="emptyMidVariant"),
    ] = None
    spotify_variant: typing_extensions.Annotated[
        typing.Optional[AssistantContextProviderVariantSpotifyVariant],
        FieldMetadata(alias="spotifyVariant"),
        pydantic.Field(alias="spotifyVariant"),
    ] = None
    youtube_variant: typing_extensions.Annotated[
        typing.Optional[AssistantContextProviderVariantYoutubeVariant],
        FieldMetadata(alias="youtubeVariant"),
        pydantic.Field(alias="youtubeVariant"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
