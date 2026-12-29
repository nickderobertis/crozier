

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_devices_platform_proto_alarm_capability import AssistantDevicesPlatformProtoAlarmCapability
from .assistant_devices_platform_proto_response_limits import AssistantDevicesPlatformProtoResponseLimits
from .assistant_devices_platform_proto_supported_device_ops import AssistantDevicesPlatformProtoSupportedDeviceOps
from .assistant_devices_platform_proto_timer_capability import AssistantDevicesPlatformProtoTimerCapability
from .assistant_devices_platform_proto_tts_output_capability import AssistantDevicesPlatformProtoTtsOutputCapability


class AssistantDevicesPlatformProtoInlinedActionCapability(UniversalBaseModel):
    alarm: typing.Optional[AssistantDevicesPlatformProtoAlarmCapability] = pydantic.Field(default=None)
    """
    Specifies capabilities for handling on-device alarms. The presence of this field, even if empty, implies that the device supports alarms.
    """

    response_limits: typing_extensions.Annotated[
        typing.Optional[AssistantDevicesPlatformProtoResponseLimits],
        FieldMetadata(alias="responseLimits"),
        pydantic.Field(
            alias="responseLimits",
            description="Specifies the size limits on responses. If message is not defined then no limits exist.",
        ),
    ] = None
    """
    Specifies the size limits on responses. If message is not defined then no limits exist.
    """

    support_sdk_execute: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="supportSdkExecute"),
        pydantic.Field(
            alias="supportSdkExecute",
            description="Whether this device model package support sdk.EXECUTE client_op (a.k.a action.devices.EXECUTE intent), which will be filled into google.assistant.embedded.v1.DeviceAction.device_request_json. It is default to true (and not public), since all 3P will depends on the device_request_json. Only internal projects like Edoras will set this to false.",
        ),
    ] = None
    """
    Whether this device model package support sdk.EXECUTE client_op (a.k.a action.devices.EXECUTE intent), which will be filled into google.assistant.embedded.v1.DeviceAction.device_request_json. It is default to true (and not public), since all 3P will depends on the device_request_json. Only internal projects like Edoras will set this to false.
    """

    supported_device_ops: typing_extensions.Annotated[
        typing.Optional[AssistantDevicesPlatformProtoSupportedDeviceOps],
        FieldMetadata(alias="supportedDeviceOps"),
        pydantic.Field(
            alias="supportedDeviceOps",
            description="Specifies capabilities for handling assistant.embedded.v1.DeviceOp.",
        ),
    ] = None
    """
    Specifies capabilities for handling assistant.embedded.v1.DeviceOp.
    """

    supports_multi_response: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="supportsMultiResponse"),
        pydantic.Field(
            alias="supportsMultiResponse",
            description="Specifies whether server can send a series of responses for a single query. Example: Routines where multiple actions to be executed one after another.",
        ),
    ] = None
    """
    Specifies whether server can send a series of responses for a single query. Example: Routines where multiple actions to be executed one after another.
    """

    timer: typing.Optional[AssistantDevicesPlatformProtoTimerCapability] = pydantic.Field(default=None)
    """
    Specifies capabilities for handling on-device timers. The presence of this field, even if empty, implies that the device supports timers.
    """

    tts_output: typing_extensions.Annotated[
        typing.Optional[AssistantDevicesPlatformProtoTtsOutputCapability],
        FieldMetadata(alias="ttsOutput"),
        pydantic.Field(
            alias="ttsOutput", description="Specifies whether client supports receiving `DeviceAction.tts_output`."
        ),
    ] = None
    """
    Specifies whether client supports receiving `DeviceAction.tts_output`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
