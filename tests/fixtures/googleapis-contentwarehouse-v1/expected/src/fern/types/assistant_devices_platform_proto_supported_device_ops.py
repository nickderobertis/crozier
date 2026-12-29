

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_devices_platform_proto_call_call_capability import AssistantDevicesPlatformProtoCallCallCapability
from .assistant_devices_platform_proto_client_reconnect_capability import (
    AssistantDevicesPlatformProtoClientReconnectCapability,
)
from .assistant_devices_platform_proto_core_dismiss_assistant_capability import (
    AssistantDevicesPlatformProtoCoreDismissAssistantCapability,
)
from .assistant_devices_platform_proto_device_modify_setting_capability import (
    AssistantDevicesPlatformProtoDeviceModifySettingCapability,
)
from .assistant_devices_platform_proto_device_take_photo_capability import (
    AssistantDevicesPlatformProtoDeviceTakePhotoCapability,
)
from .assistant_devices_platform_proto_execution_wait_capability import (
    AssistantDevicesPlatformProtoExecutionWaitCapability,
)
from .assistant_devices_platform_proto_media_next_capability import AssistantDevicesPlatformProtoMediaNextCapability
from .assistant_devices_platform_proto_media_pause_capability import AssistantDevicesPlatformProtoMediaPauseCapability
from .assistant_devices_platform_proto_media_play_media_capability import (
    AssistantDevicesPlatformProtoMediaPlayMediaCapability,
)
from .assistant_devices_platform_proto_media_previous_capability import (
    AssistantDevicesPlatformProtoMediaPreviousCapability,
)
from .assistant_devices_platform_proto_media_resume_capability import AssistantDevicesPlatformProtoMediaResumeCapability
from .assistant_devices_platform_proto_media_show_controls_capability import (
    AssistantDevicesPlatformProtoMediaShowControlsCapability,
)
from .assistant_devices_platform_proto_media_stop_capability import AssistantDevicesPlatformProtoMediaStopCapability
from .assistant_devices_platform_proto_provider_fulfill_capability import (
    AssistantDevicesPlatformProtoProviderFulfillCapability,
)
from .assistant_devices_platform_proto_provider_open_capability import (
    AssistantDevicesPlatformProtoProviderOpenCapability,
)
from .assistant_devices_platform_proto_send_chat_message_capability import (
    AssistantDevicesPlatformProtoSendChatMessageCapability,
)


class AssistantDevicesPlatformProtoSupportedDeviceOps(UniversalBaseModel):
    """
    This message will specify supports for fields in |assistant.embedded.v1.DeviceOp|, for a device model package. See go/easi-client-op2 for more info. Next ID: 17
    """

    call_call: typing_extensions.Annotated[
        typing.Optional[AssistantDevicesPlatformProtoCallCallCapability],
        FieldMetadata(alias="callCall"),
        pydantic.Field(
            alias="callCall",
            description="|call_call| specifies the support for the call.CALL clientop, and the corresponding call_call field in assistant.embedded.v1.DeviceOp.",
        ),
    ] = None
    """
    |call_call| specifies the support for the call.CALL clientop, and the corresponding call_call field in assistant.embedded.v1.DeviceOp.
    """

    client_reconnect: typing_extensions.Annotated[
        typing.Optional[AssistantDevicesPlatformProtoClientReconnectCapability],
        FieldMetadata(alias="clientReconnect"),
        pydantic.Field(
            alias="clientReconnect",
            description="|client_reconnect| indicates support for client.RECONNECT using assistant.embedded.v1.DeviceOp. There is an alternative API/capability for client.RECONNECT specified in RoutineCapability.supports_reconnect. Client should choose between this and RoutineCapability but not both.",
        ),
    ] = None
    """
    |client_reconnect| indicates support for client.RECONNECT using assistant.embedded.v1.DeviceOp. There is an alternative API/capability for client.RECONNECT specified in RoutineCapability.supports_reconnect. Client should choose between this and RoutineCapability but not both.
    """

    core_dismiss_assistant: typing_extensions.Annotated[
        typing.Optional[AssistantDevicesPlatformProtoCoreDismissAssistantCapability],
        FieldMetadata(alias="coreDismissAssistant"),
        pydantic.Field(
            alias="coreDismissAssistant",
            description="[core_dismiss_assistant] specifies the support for core.DISMISS_ASSISTANT client_op and the corresponding core_dismiss_assistant field in assistant.embedded.v1.DeviceOp.",
        ),
    ] = None
    """
    [core_dismiss_assistant] specifies the support for core.DISMISS_ASSISTANT client_op and the corresponding core_dismiss_assistant field in assistant.embedded.v1.DeviceOp.
    """

    device_modify_setting: typing_extensions.Annotated[
        typing.Optional[AssistantDevicesPlatformProtoDeviceModifySettingCapability],
        FieldMetadata(alias="deviceModifySetting"),
        pydantic.Field(
            alias="deviceModifySetting",
            description="|device_modify_setting| specifies the support for device.MODIFY_SETTING client_op, and the corresponding device_modify_setting field in assistant.embedded.v1.DeviceOp.",
        ),
    ] = None
    """
    |device_modify_setting| specifies the support for device.MODIFY_SETTING client_op, and the corresponding device_modify_setting field in assistant.embedded.v1.DeviceOp.
    """

    device_take_photo: typing_extensions.Annotated[
        typing.Optional[AssistantDevicesPlatformProtoDeviceTakePhotoCapability],
        FieldMetadata(alias="deviceTakePhoto"),
        pydantic.Field(
            alias="deviceTakePhoto",
            description="[device_take_photo] specifies the support for the device.TAKE_PHOTO clientop, and the corresponding device_take_photo field in assistant.embedded.v1.DeviceOp.",
        ),
    ] = None
    """
    [device_take_photo] specifies the support for the device.TAKE_PHOTO clientop, and the corresponding device_take_photo field in assistant.embedded.v1.DeviceOp.
    """

    execution_wait: typing_extensions.Annotated[
        typing.Optional[AssistantDevicesPlatformProtoExecutionWaitCapability],
        FieldMetadata(alias="executionWait"),
        pydantic.Field(
            alias="executionWait",
            description="|execution_wait| specifies the support for execution.WAIT client_op, and the corresponding execution_wait field in assistant.embedded.v1.DeviceOp.",
        ),
    ] = None
    """
    |execution_wait| specifies the support for execution.WAIT client_op, and the corresponding execution_wait field in assistant.embedded.v1.DeviceOp.
    """

    media_next: typing_extensions.Annotated[
        typing.Optional[AssistantDevicesPlatformProtoMediaNextCapability],
        FieldMetadata(alias="mediaNext"),
        pydantic.Field(alias="mediaNext"),
    ] = None
    media_pause: typing_extensions.Annotated[
        typing.Optional[AssistantDevicesPlatformProtoMediaPauseCapability],
        FieldMetadata(alias="mediaPause"),
        pydantic.Field(alias="mediaPause"),
    ] = None
    media_play_media: typing_extensions.Annotated[
        typing.Optional[AssistantDevicesPlatformProtoMediaPlayMediaCapability],
        FieldMetadata(alias="mediaPlayMedia"),
        pydantic.Field(alias="mediaPlayMedia"),
    ] = None
    media_previous: typing_extensions.Annotated[
        typing.Optional[AssistantDevicesPlatformProtoMediaPreviousCapability],
        FieldMetadata(alias="mediaPrevious"),
        pydantic.Field(alias="mediaPrevious"),
    ] = None
    media_resume: typing_extensions.Annotated[
        typing.Optional[AssistantDevicesPlatformProtoMediaResumeCapability],
        FieldMetadata(alias="mediaResume"),
        pydantic.Field(alias="mediaResume"),
    ] = None
    media_show_controls: typing_extensions.Annotated[
        typing.Optional[AssistantDevicesPlatformProtoMediaShowControlsCapability],
        FieldMetadata(alias="mediaShowControls"),
        pydantic.Field(alias="mediaShowControls"),
    ] = None
    media_stop: typing_extensions.Annotated[
        typing.Optional[AssistantDevicesPlatformProtoMediaStopCapability],
        FieldMetadata(alias="mediaStop"),
        pydantic.Field(alias="mediaStop"),
    ] = None
    provider_fulfill: typing_extensions.Annotated[
        typing.Optional[AssistantDevicesPlatformProtoProviderFulfillCapability],
        FieldMetadata(alias="providerFulfill"),
        pydantic.Field(
            alias="providerFulfill",
            description="|provider_fulfill| specifies the support for provider.FULFILL client_op, and the corresponding provider_fulfill field in assistant.embedded.v1.DeviceOp.",
        ),
    ] = None
    """
    |provider_fulfill| specifies the support for provider.FULFILL client_op, and the corresponding provider_fulfill field in assistant.embedded.v1.DeviceOp.
    """

    provider_open: typing_extensions.Annotated[
        typing.Optional[AssistantDevicesPlatformProtoProviderOpenCapability],
        FieldMetadata(alias="providerOpen"),
        pydantic.Field(
            alias="providerOpen",
            description="|provider_open| specifies the support for provider.OPEN client_op, and the corresponding provider_open field in assistant.embedded.v1.DeviceOp.",
        ),
    ] = None
    """
    |provider_open| specifies the support for provider.OPEN client_op, and the corresponding provider_open field in assistant.embedded.v1.DeviceOp.
    """

    send_chat_message: typing_extensions.Annotated[
        typing.Optional[AssistantDevicesPlatformProtoSendChatMessageCapability],
        FieldMetadata(alias="sendChatMessage"),
        pydantic.Field(
            alias="sendChatMessage",
            description="|send_chat_message| specifies the support for the chat_message.SEND clientop, and the corresponding send_chat_message field in assistant.embedded.v1.DeviceOp.",
        ),
    ] = None
    """
    |send_chat_message| specifies the support for the chat_message.SEND clientop, and the corresponding send_chat_message field in assistant.embedded.v1.DeviceOp.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
