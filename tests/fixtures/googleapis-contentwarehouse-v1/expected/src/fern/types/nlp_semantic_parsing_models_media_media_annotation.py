

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_models_media_audiobook_info import NlpSemanticParsingModelsMediaAudiobookInfo
from .nlp_semantic_parsing_models_media_media_annotation_content_type import (
    NlpSemanticParsingModelsMediaMediaAnnotationContentType,
)
from .nlp_semantic_parsing_models_media_media_annotation_personal_data_ingestion_engine import (
    NlpSemanticParsingModelsMediaMediaAnnotationPersonalDataIngestionEngine,
)
from .nlp_semantic_parsing_models_media_media_annotation_playlist_visibility import (
    NlpSemanticParsingModelsMediaMediaAnnotationPlaylistVisibility,
)
from .nlp_semantic_parsing_models_media_media_annotation_source import (
    NlpSemanticParsingModelsMediaMediaAnnotationSource,
)
from .nlp_semantic_parsing_models_media_media_provider_info import NlpSemanticParsingModelsMediaMediaProviderInfo
from .nlp_semantic_parsing_models_media_news_info import NlpSemanticParsingModelsMediaNewsInfo
from .nlp_semantic_parsing_models_media_podcast_info import NlpSemanticParsingModelsMediaPodcastInfo
from .nlp_semantic_parsing_models_media_purchase_info import NlpSemanticParsingModelsMediaPurchaseInfo
from .nlp_semantic_parsing_models_media_radio_info import NlpSemanticParsingModelsMediaRadioInfo
from .nlp_semantic_parsing_models_media_rental_info import NlpSemanticParsingModelsMediaRentalInfo
from .nlp_semantic_parsing_models_media_you_tube_playlist_info import NlpSemanticParsingModelsMediaYouTubePlaylistInfo


class NlpSemanticParsingModelsMediaMediaAnnotation(UniversalBaseModel):
    """
    Annotation for media entities. Next ID: 17
    """

    artist_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="artistName"),
        pydantic.Field(
            alias="artistName", description="Name of the artist (if applicable). Used for songs and albums."
        ),
    ] = None
    """
    Name of the artist (if applicable). Used for songs and albums.
    """

    audiobook_info: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsMediaAudiobookInfo],
        FieldMetadata(alias="audiobookInfo"),
        pydantic.Field(alias="audiobookInfo", description="Additional info specific to an audiobook (if applicable)."),
    ] = None
    """
    Additional info specific to an audiobook (if applicable).
    """

    content_type: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsMediaMediaAnnotationContentType],
        FieldMetadata(alias="contentType"),
        pydantic.Field(
            alias="contentType",
            description="Type of the media content. This field is not always populated, but only when this annotation is used to represent an individual media item, e.g., when it is the value of an intent argument storing a media object to play.",
        ),
    ] = None
    """
    Type of the media content. This field is not always populated, but only when this annotation is used to represent an individual media item, e.g., when it is the value of an intent argument storing a media object to play.
    """

    image: typing.Optional[typing.List["AssistantApiCoreTypesImage"]] = pydantic.Field(default=None)
    """
    Images of the media.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of the media. Required.
    """

    news_info: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsMediaNewsInfo],
        FieldMetadata(alias="newsInfo"),
        pydantic.Field(
            alias="newsInfo", description="Additional info specific to a news audio/video stream (if applicable)."
        ),
    ] = None
    """
    Additional info specific to a news audio/video stream (if applicable).
    """

    personal_data_ingestion_engine: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsMediaMediaAnnotationPersonalDataIngestionEngine],
        FieldMetadata(alias="personalDataIngestionEngine"),
        pydantic.Field(alias="personalDataIngestionEngine", description="The personal ingestion engine."),
    ] = None
    """
    The personal ingestion engine.
    """

    playlist_visibility: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsMediaMediaAnnotationPlaylistVisibility],
        FieldMetadata(alias="playlistVisibility"),
        pydantic.Field(alias="playlistVisibility", description="Visibility setting of the retrieved playlist."),
    ] = None
    """
    Visibility setting of the retrieved playlist.
    """

    podcast_info: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsMediaPodcastInfo],
        FieldMetadata(alias="podcastInfo"),
        pydantic.Field(alias="podcastInfo", description="Additional info specific to podcast stream (if applicable)."),
    ] = None
    """
    Additional info specific to podcast stream (if applicable).
    """

    primary_entity_mid: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="primaryEntityMid"), pydantic.Field(alias="primaryEntityMid")
    ] = None
    provider_info: typing_extensions.Annotated[
        typing.Optional[typing.List[NlpSemanticParsingModelsMediaMediaProviderInfo]],
        FieldMetadata(alias="providerInfo"),
        pydantic.Field(alias="providerInfo", description="List of providers and their deeplinks."),
    ] = None
    """
    List of providers and their deeplinks.
    """

    purchase_info: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsMediaPurchaseInfo],
        FieldMetadata(alias="purchaseInfo"),
        pydantic.Field(
            alias="purchaseInfo",
            description="Purchase info for purchased or preordered movies, episodes, seasons, tv shows.",
        ),
    ] = None
    """
    Purchase info for purchased or preordered movies, episodes, seasons, tv shows.
    """

    radio_info: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsMediaRadioInfo],
        FieldMetadata(alias="radioInfo"),
        pydantic.Field(
            alias="radioInfo",
            description="Only one of these fields should be set depending on the type of the content. oneof content_specific_info { Additional info specific to a radio station (if applicable).",
        ),
    ] = None
    """
    Only one of these fields should be set depending on the type of the content. oneof content_specific_info { Additional info specific to a radio station (if applicable).
    """

    rental_info: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsMediaRentalInfo],
        FieldMetadata(alias="rentalInfo"),
        pydantic.Field(alias="rentalInfo", description="Rental info for rented movies."),
    ] = None
    """
    Rental info for rented movies.
    """

    source: typing.Optional[NlpSemanticParsingModelsMediaMediaAnnotationSource] = None
    youtube_playlist_info: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsMediaYouTubePlaylistInfo],
        FieldMetadata(alias="youtubePlaylistInfo"),
        pydantic.Field(
            alias="youtubePlaylistInfo", description="Additional info specific to YouTube playlist (if applicable)."
        ),
    ] = None
    """
    Additional info specific to YouTube playlist (if applicable).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .assistant_api_core_types_image import AssistantApiCoreTypesImage

update_forward_refs(NlpSemanticParsingModelsMediaMediaAnnotation, AssistantApiCoreTypesImage=AssistantApiCoreTypesImage)
