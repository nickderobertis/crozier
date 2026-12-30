

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantDevicesPlatformProtoTtsOutputCapability(UniversalBaseModel):
    """
    Capabilities with regard to support of outputting TTS.
    """

    supports_structured_tts: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="supportsStructuredTts"),
        pydantic.Field(
            alias="supportsStructuredTts",
            description="Specifies whether client supports out-of-band TTS synthesis. When this is enabled, client could receive TTS request message in `SpeechOutputArgs.structured_tts` which it can then use to make request to S3 for synthesizing TTS audio.",
        ),
    ] = None
    """
    Specifies whether client supports out-of-band TTS synthesis. When this is enabled, client could receive TTS request message in `SpeechOutputArgs.structured_tts` which it can then use to make request to S3 for synthesizing TTS audio.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
