

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiLensPerceptionCapabilitiesLensCapabilitiesText(UniversalBaseModel):
    """
    Text recognition capability.
    """

    is_text_to_speech_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isTextToSpeechSupported"),
        pydantic.Field(alias="isTextToSpeechSupported", description="Indicates whether text-to-speech is supported."),
    ] = None
    """
    Indicates whether text-to-speech is supported.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
