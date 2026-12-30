

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_models_media_deeplink_info import NlpSemanticParsingModelsMediaDeeplinkInfo


class NlpSemanticParsingModelsMediaMediaProviderInfo(UniversalBaseModel):
    """
    A media provider and the deeplinks provided by the provider. MediaProviderInfo is an abstraction for topics of multiple media related KG types under /base/mediaasset domain and /media_common. It's often eligible for topics of media related KG types like /broadcast/radio_station, /film/film, /music/artist, /music/album, /music/recording_cluster, /music/recording, /tv/tv_program, etc. See go/media-pq for design details. Next ID: 6
    """

    deeplink_info: typing_extensions.Annotated[
        typing.Optional[typing.List[NlpSemanticParsingModelsMediaDeeplinkInfo]],
        FieldMetadata(alias="deeplinkInfo"),
        pydantic.Field(
            alias="deeplinkInfo",
            description="Deeplinks provided by the provider. If empty it indicates that the media is unavailable with the provider, e.g. due to country restrictions or limited catalog.",
        ),
    ] = None
    """
    Deeplinks provided by the provider. If empty it indicates that the media is unavailable with the provider, e.g. due to country restrictions or limited catalog.
    """

    kg_provider_key: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="kgProviderKey"),
        pydantic.Field(
            alias="kgProviderKey",
            description='The unique and reverse unique provider enumerator in KG (e.g., "ORANGE_SPAIN" for /g/11h6nkfyrm). It is more stable than the KG mid. See go/kema-api#keys. Some mids cannot have the enumerator property due to historical reason (e.g., multiple media providers were created for iTunes and only ""/g/11fhyxjwt5" has provider enumerator as "ITUNES_NEW" in KG). These entities need to have hard-coded key (e.g., "/m/019g58" has key "ITUNES") kept outside of KG.',
        ),
    ] = None
    """
    The unique and reverse unique provider enumerator in KG (e.g., "ORANGE_SPAIN" for /g/11h6nkfyrm). It is more stable than the KG mid. See go/kema-api#keys. Some mids cannot have the enumerator property due to historical reason (e.g., multiple media providers were created for iTunes and only ""/g/11fhyxjwt5" has provider enumerator as "ITUNES_NEW" in KG). These entities need to have hard-coded key (e.g., "/m/019g58" has key "ITUNES") kept outside of KG.
    """

    media_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="mediaId"),
        pydantic.Field(
            alias="mediaId",
            description="Media ID of a MediaItem in a MediaBrowseTree (MBT). This field is used to play a specific media item from MBT using playFromMediaId API.",
        ),
    ] = None
    """
    Media ID of a MediaItem in a MediaBrowseTree (MBT). This field is used to play a specific media item from MBT using playFromMediaId API.
    """

    provider_mid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="providerMid"),
        pydantic.Field(alias="providerMid", description="The machine ID (MID) of the media provider."),
    ] = None
    """
    The machine ID (MID) of the media provider.
    """

    provider_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="providerName"),
        pydantic.Field(alias="providerName", description="The name of the media provider."),
    ] = None
    """
    The name of the media provider.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
