

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_camera_receiver_capabilities import AssistantApiCameraReceiverCapabilities
from .assistant_api_cast_capabilities_group_type import AssistantApiCastCapabilitiesGroupType
from .assistant_api_core_types_device_id import AssistantApiCoreTypesDeviceId


class AssistantApiCastCapabilities(UniversalBaseModel):
    """
    These capabilities represent capabilities that have to do with casting that pertain to this device. Next ID: 9
    """

    camera_receiver_capabilities: typing_extensions.Annotated[
        typing.Optional[AssistantApiCameraReceiverCapabilities],
        FieldMetadata(alias="cameraReceiverCapabilities"),
        pydantic.Field(
            alias="cameraReceiverCapabilities",
            description="Whether the device has limited camera stream capability and if yes, which receivers are supported.",
        ),
    ] = None
    """
    Whether the device has limited camera stream capability and if yes, which receivers are supported.
    """

    camera_stream_supported_protocols: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="cameraStreamSupportedProtocols"),
        pydantic.Field(
            alias="cameraStreamSupportedProtocols",
            description='The supported protocols for camera streaming. The value is used as string in go/smarthome-internal-api#camera-stream, so using a string for this field instead of an enum. Supported protocols: (align the definition in go/smarthome-camerastream-trait) - "hls": HTTP Live Streaming - "dash": Dynamic Adaptive Streaming over HTTP - "smooth_stream": Smooth Streaming - "progressive_mp4": Progressive MP4 (will likely only be used for Clips) - "webrtc": WebRTC (currently, only H.264 is supported) - "nexustalk": Internal-only protocol used for Nest',
        ),
    ] = None
    """
    The supported protocols for camera streaming. The value is used as string in go/smarthome-internal-api#camera-stream, so using a string for this field instead of an enum. Supported protocols: (align the definition in go/smarthome-camerastream-trait) - "hls": HTTP Live Streaming - "dash": Dynamic Adaptive Streaming over HTTP - "smooth_stream": Smooth Streaming - "progressive_mp4": Progressive MP4 (will likely only be used for Clips) - "webrtc": WebRTC (currently, only H.264 is supported) - "nexustalk": Internal-only protocol used for Nest
    """

    can_receive_cast: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="canReceiveCast"),
        pydantic.Field(alias="canReceiveCast", description="True if we can cast things to this device."),
    ] = None
    """
    True if we can cast things to this device.
    """

    device_id: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesDeviceId],
        FieldMetadata(alias="deviceId"),
        pydantic.Field(
            alias="deviceId",
            description="Optional for primarily cast devices (e.g., Chirp, Chromecast). For devices that are NOT primarily cast devices, but having a cast receiver as secondary functionality, this field SHOULD store the cast-device-id to be used to send remote casting commands to the device. Example: Android TV, which supports both Android-native actions as well as remote casting using its built-in cast receiver. Android TV device id contains a DUSI id, which is not a cast-device-id. When executing a cast command on the Android TV, this field is used to route the cast command (through CloudCastService) to the cast receiver on the device.",
        ),
    ] = None
    """
    Optional for primarily cast devices (e.g., Chirp, Chromecast). For devices that are NOT primarily cast devices, but having a cast receiver as secondary functionality, this field SHOULD store the cast-device-id to be used to send remote casting commands to the device. Example: Android TV, which supports both Android-native actions as well as remote casting using its built-in cast receiver. Android TV device id contains a DUSI id, which is not a cast-device-id. When executing a cast command on the Android TV, this field is used to route the cast command (through CloudCastService) to the cast receiver on the device.
    """

    dynamic_groups_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="dynamicGroupsSupported"),
        pydantic.Field(
            alias="dynamicGroupsSupported",
            description="Whether this device supports dynamic groups or not. It implies if a Stream Control operation (transfer, expansion, and contraction) could be applied on this device since Stream Control is implemented as part of dynamic groups (ie, adding/removing devices from playback)",
        ),
    ] = None
    """
    Whether this device supports dynamic groups or not. It implies if a Stream Control operation (transfer, expansion, and contraction) could be applied on this device since Stream Control is implemented as part of dynamic groups (ie, adding/removing devices from playback)
    """

    group_type: typing_extensions.Annotated[
        typing.Optional[AssistantApiCastCapabilitiesGroupType],
        FieldMetadata(alias="groupType"),
        pydantic.Field(alias="groupType"),
    ] = None
    overlay_applications_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="overlayApplicationsSupported"),
        pydantic.Field(
            alias="overlayApplicationsSupported",
            description="Whether UI overlay applications are supported on this device. It's used by Chromecast only.",
        ),
    ] = None
    """
    Whether UI overlay applications are supported on this device. It's used by Chromecast only.
    """

    yeti_gaming_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="yetiGamingSupported"),
        pydantic.Field(
            alias="yetiGamingSupported",
            description="Whether the device supports playing games through Yeti. This is set by the cast device when the device is updated: Chromecast updates -> Chromecast registers its capabilities with CCS -> CCS passes the capabilities to the AssistantSettingsService -> AssistantSettingsService stores the device's capabilities. go/yeti-gaming-supported-cast-capability",
        ),
    ] = None
    """
    Whether the device supports playing games through Yeti. This is set by the cast device when the device is updated: Chromecast updates -> Chromecast registers its capabilities with CCS -> CCS passes the capabilities to the AssistantSettingsService -> AssistantSettingsService stores the device's capabilities. go/yeti-gaming-supported-cast-capability
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
