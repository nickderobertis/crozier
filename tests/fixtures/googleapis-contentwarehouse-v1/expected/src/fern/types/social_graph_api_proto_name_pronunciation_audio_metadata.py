

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .social_graph_api_proto_name_pronunciation_audio_metadata_audio_source import (
    SocialGraphApiProtoNamePronunciationAudioMetadataAudioSource,
)
from .social_graph_api_proto_name_pronunciation_audio_metadata_audio_state import (
    SocialGraphApiProtoNamePronunciationAudioMetadataAudioState,
)


class SocialGraphApiProtoNamePronunciationAudioMetadata(UniversalBaseModel):
    """
    Metadata for a user's name pronunciation audio. Proto message is shared between merged_person and FBS.
    """

    audio_source: typing_extensions.Annotated[
        typing.Optional[SocialGraphApiProtoNamePronunciationAudioMetadataAudioSource],
        FieldMetadata(alias="audioSource"),
        pydantic.Field(alias="audioSource", description="Stored. Updated on pronunciation creates and updates."),
    ] = None
    """
    Stored. Updated on pronunciation creates and updates.
    """

    audio_state: typing_extensions.Annotated[
        typing.Optional[SocialGraphApiProtoNamePronunciationAudioMetadataAudioState],
        FieldMetadata(alias="audioState"),
        pydantic.Field(alias="audioState", description="Stored."),
    ] = None
    """
    Stored.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
