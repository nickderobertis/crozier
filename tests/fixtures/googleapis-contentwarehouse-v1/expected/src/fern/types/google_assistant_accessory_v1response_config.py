

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_assistant_accessory_v1audio_out_config import GoogleAssistantAccessoryV1AudioOutConfig
from .google_assistant_accessory_v1device_config import GoogleAssistantAccessoryV1DeviceConfig
from .google_assistant_accessory_v1device_state import GoogleAssistantAccessoryV1DeviceState
from .google_assistant_accessory_v1response_config_response_type import (
    GoogleAssistantAccessoryV1ResponseConfigResponseType,
)
from .google_assistant_accessory_v1screen_out_config import GoogleAssistantAccessoryV1ScreenOutConfig


class GoogleAssistantAccessoryV1ResponseConfig(UniversalBaseModel):
    """
    Configuration for the response. Next Id: 11
    """

    audio_out_config: typing_extensions.Annotated[
        typing.Optional[GoogleAssistantAccessoryV1AudioOutConfig],
        FieldMetadata(alias="audioOutConfig"),
        pydantic.Field(alias="audioOutConfig", description="Specifies the current audio mode on the device."),
    ] = None
    """
    Specifies the current audio mode on the device.
    """

    device_config: typing_extensions.Annotated[
        typing.Optional[GoogleAssistantAccessoryV1DeviceConfig],
        FieldMetadata(alias="deviceConfig"),
        pydantic.Field(alias="deviceConfig", description="Configuration related to a specific device."),
    ] = None
    """
    Configuration related to a specific device.
    """

    device_interaction: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="deviceInteraction"),
        pydantic.Field(
            alias="deviceInteraction",
            description="The client interaction to be sent to Assistant. This is a assistant.embedded.v1.DeviceInteraction message in serialized binary proto format.",
        ),
    ] = None
    """
    The client interaction to be sent to Assistant. This is a assistant.embedded.v1.DeviceInteraction message in serialized binary proto format.
    """

    device_state: typing_extensions.Annotated[
        typing.Optional[GoogleAssistantAccessoryV1DeviceState],
        FieldMetadata(alias="deviceState"),
        pydantic.Field(
            alias="deviceState",
            description="Device state to pass to the Assistant server to use in calculating the response.",
        ),
    ] = None
    """
    Device state to pass to the Assistant server to use in calculating the response.
    """

    initial_audio_bytes: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="initialAudioBytes"),
        pydantic.Field(alias="initialAudioBytes", description="Specifies the initial bytes of TTS audio to send."),
    ] = None
    """
    Specifies the initial bytes of TTS audio to send.
    """

    is_new_conversation: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isNewConversation"),
        pydantic.Field(
            alias="isNewConversation",
            description="If true, the server will treat the request as a new conversation and not use state from the prior request. Set this field to true when the conversation should be restarted, such as after a device reboot, or after a significant lapse of time since the prior query.",
        ),
    ] = None
    """
    If true, the server will treat the request as a new conversation and not use state from the prior request. Set this field to true when the conversation should be restarted, such as after a device reboot, or after a significant lapse of time since the prior query.
    """

    output_sample_rate_hz: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="outputSampleRateHz"),
        pydantic.Field(
            alias="outputSampleRateHz",
            description="Specifies the desired audio sample rate of the output TTS stream in Hz.",
        ),
    ] = None
    """
    Specifies the desired audio sample rate of the output TTS stream in Hz.
    """

    response_type: typing_extensions.Annotated[
        typing.Optional[GoogleAssistantAccessoryV1ResponseConfigResponseType],
        FieldMetadata(alias="responseType"),
        pydantic.Field(alias="responseType", description="Specifies the requested response type."),
    ] = None
    """
    Specifies the requested response type.
    """

    screen_out_config: typing_extensions.Annotated[
        typing.Optional[GoogleAssistantAccessoryV1ScreenOutConfig],
        FieldMetadata(alias="screenOutConfig"),
        pydantic.Field(
            alias="screenOutConfig",
            description="Specifies the desired format to use when server returns a visual screen response.",
        ),
    ] = None
    """
    Specifies the desired format to use when server returns a visual screen response.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
