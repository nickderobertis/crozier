

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_settings_personalization_metadata_face_match import (
    AssistantApiSettingsPersonalizationMetadataFaceMatch,
)
from .assistant_api_settings_personalization_metadata_personal_results import (
    AssistantApiSettingsPersonalizationMetadataPersonalResults,
)
from .assistant_api_settings_personalization_metadata_voice_match import (
    AssistantApiSettingsPersonalizationMetadataVoiceMatch,
)


class AssistantApiSettingsPersonalizationMetadata(UniversalBaseModel):
    face_match: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsPersonalizationMetadataFaceMatch],
        FieldMetadata(alias="faceMatch"),
        pydantic.Field(alias="faceMatch"),
    ] = None
    personal_results: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsPersonalizationMetadataPersonalResults],
        FieldMetadata(alias="personalResults"),
        pydantic.Field(alias="personalResults"),
    ] = None
    voice_match: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsPersonalizationMetadataVoiceMatch],
        FieldMetadata(alias="voiceMatch"),
        pydantic.Field(alias="voiceMatch"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
