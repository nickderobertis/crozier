

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_person_field_metadata import (
    AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata,
)
from .social_graph_api_proto_name_pronunciation_audio_metadata import SocialGraphApiProtoNamePronunciationAudioMetadata


class AppsPeopleOzExternalMergedpeopleapiNamePronunciationAudioMetadataInfo(UniversalBaseModel):
    """
    Pronunciation audio metadata info. See go/name-pronunciation-backend. The metadata itself tracks the state of a user's name pronunciation audio.
    """

    metadata: typing.Optional[AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata] = None
    name_pronunciation_audio_metadata: typing_extensions.Annotated[
        typing.Optional[SocialGraphApiProtoNamePronunciationAudioMetadata],
        FieldMetadata(alias="namePronunciationAudioMetadata"),
        pydantic.Field(
            alias="namePronunciationAudioMetadata", description="Actual metadata proto, shared with FBS backends."
        ),
    ] = None
    """
    Actual metadata proto, shared with FBS backends.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
