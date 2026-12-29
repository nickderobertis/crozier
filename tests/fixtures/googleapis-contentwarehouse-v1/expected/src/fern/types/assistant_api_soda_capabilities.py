

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiSodaCapabilities(UniversalBaseModel):
    """
    Capabilities related to SODA (Speech On-Device API). Next ID: 5
    """

    supports_hotword_sensitivity: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="supportsHotwordSensitivity"),
        pydantic.Field(
            alias="supportsHotwordSensitivity",
            description="Whether the device supports different levels of hotword sensitivity. go/hotword-sensitivity-prd",
        ),
    ] = None
    """
    Whether the device supports different levels of hotword sensitivity. go/hotword-sensitivity-prd
    """

    supports_simple_stop: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="supportsSimpleStop"),
        pydantic.Field(
            alias="supportsSimpleStop",
            description='Whether Simple Stop (go/simple-stop) is enabled on the device. Simple stop allows users to stop firing alarms and timers by just saying "stop" without first saying the hotword.',
        ),
    ] = None
    """
    Whether Simple Stop (go/simple-stop) is enabled on the device. Simple stop allows users to stop firing alarms and timers by just saying "stop" without first saying the hotword.
    """

    supports_speaker_id: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="supportsSpeakerId"),
        pydantic.Field(
            alias="supportsSpeakerId",
            description="Whether the device supports speaker-id (speaker identification based on hotword and/or spoken query - go/speaker-id). Note: there are existing devices that support speaker-id but does not have this capability set. Not having this field populated doesn't necessarily mean the device doesn't support speaker-id.",
        ),
    ] = None
    """
    Whether the device supports speaker-id (speaker identification based on hotword and/or spoken query - go/speaker-id). Note: there are existing devices that support speaker-id but does not have this capability set. Not having this field populated doesn't necessarily mean the device doesn't support speaker-id.
    """

    supports_warm_words: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="supportsWarmWords"),
        pydantic.Field(
            alias="supportsWarmWords", description="Whether the device supports WarmWords (go/warm-words-framework)."
        ),
    ] = None
    """
    Whether the device supports WarmWords (go/warm-words-framework).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
