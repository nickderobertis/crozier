

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_logs_device_info_log_connectivity import AssistantLogsDeviceInfoLogConnectivity
from .assistant_logs_device_info_log_distance import AssistantLogsDeviceInfoLogDistance
from .assistant_logs_device_info_log_eliminating_lumos_processor import (
    AssistantLogsDeviceInfoLogEliminatingLumosProcessor,
)
from .assistant_logs_device_info_log_media_device_type import AssistantLogsDeviceInfoLogMediaDeviceType
from .assistant_logs_device_info_log_surface_type import AssistantLogsDeviceInfoLogSurfaceType
from .assistant_logs_device_media_session_log import AssistantLogsDeviceMediaSessionLog
from .assistant_logs_media_capabilities import AssistantLogsMediaCapabilities
from .assistant_logs_settings_device_id_log import AssistantLogsSettingsDeviceIdLog


class AssistantLogsDeviceInfoLog(UniversalBaseModel):
    """
    The information related to the device. Next ID: 18
    """

    arbitration_device_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="arbitrationDeviceId"),
        pydantic.Field(
            alias="arbitrationDeviceId",
            description="Device identifier string for the current device used in the arbitration service.",
        ),
    ] = None
    """
    Device identifier string for the current device used in the arbitration service.
    """

    connectivity: typing.Optional[AssistantLogsDeviceInfoLogConnectivity] = None
    device_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="deviceId"),
        pydantic.Field(
            alias="deviceId",
            description="The identification of the device. DeviceId (go/as-device-id) has multiple fields. To consloidate it to a single to make dremel easier, we use the string obtained by calling go/get-device-id.",
        ),
    ] = None
    """
    The identification of the device. DeviceId (go/as-device-id) has multiple fields. To consloidate it to a single to make dremel easier, we use the string obtained by calling go/get-device-id.
    """

    device_id_log: typing_extensions.Annotated[
        typing.Optional[AssistantLogsSettingsDeviceIdLog],
        FieldMetadata(alias="deviceIdLog"),
        pydantic.Field(
            alias="deviceIdLog",
            description="The identification of the device. The logging version of the full DeviceId.",
        ),
    ] = None
    """
    The identification of the device. The logging version of the full DeviceId.
    """

    device_index: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="deviceIndex"),
        pydantic.Field(
            alias="deviceIndex",
            description="We index linked devices and log these index to avoid logging device_id. device_index should always be a positive number or -1. -1 means this device is not in homegraph.",
        ),
    ] = None
    """
    We index linked devices and log these index to avoid logging device_id. device_index should always be a positive number or -1. -1 means this device is not in homegraph.
    """

    device_model_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="deviceModelId"),
        pydantic.Field(
            alias="deviceModelId",
            description="This is the device_model_id field in device_settings proto. It has the same value for the same type of devices. e.g. Sonos.Sonos One.S13",
        ),
    ] = None
    """
    This is the device_model_id field in device_settings proto. It has the same value for the same type of devices. e.g. Sonos.Sonos One.S13
    """

    distance: typing.Optional[AssistantLogsDeviceInfoLogDistance] = pydantic.Field(default=None)
    """
    LINT.ThenChange(//depot/google3/assistant/context/proto/device_arbitration.proto:EstimatedRelativeDistance)
    """

    eliminating_lumos_processor: typing_extensions.Annotated[
        typing.Optional[AssistantLogsDeviceInfoLogEliminatingLumosProcessor],
        FieldMetadata(alias="eliminatingLumosProcessor"),
        pydantic.Field(
            alias="eliminatingLumosProcessor",
            description="The lumos processor which eliminated this device, if applicable",
        ),
    ] = None
    """
    The lumos processor which eliminated this device, if applicable
    """

    home_structure_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="homeStructureId"),
        pydantic.Field(alias="homeStructureId", description="The home structure id of the device."),
    ] = None
    """
    The home structure id of the device.
    """

    is_remote: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isRemote"), pydantic.Field(alias="isRemote")
    ] = None
    is_tethered: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isTethered"),
        pydantic.Field(
            alias="isTethered",
            description="This flag indicates this is a non-local device that is tethered to local/originating device. Tethered device is a special case of is_remote and typically used in wearable scenarios. This is always false for local device and when it is true, it implies is_remote is also true.",
        ),
    ] = None
    """
    This flag indicates this is a non-local device that is tethered to local/originating device. Tethered device is a special case of is_remote and typically used in wearable scenarios. This is always false for local device and when it is true, it implies is_remote is also true.
    """

    media_capabilities: typing_extensions.Annotated[
        typing.Optional[AssistantLogsMediaCapabilities],
        FieldMetadata(alias="mediaCapabilities"),
        pydantic.Field(alias="mediaCapabilities"),
    ] = None
    media_device_type: typing_extensions.Annotated[
        typing.Optional[AssistantLogsDeviceInfoLogMediaDeviceType],
        FieldMetadata(alias="mediaDeviceType"),
        pydantic.Field(alias="mediaDeviceType"),
    ] = None
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    User defined device name
    """

    sessions: typing.Optional[typing.List[AssistantLogsDeviceMediaSessionLog]] = pydantic.Field(default=None)
    """
    This field should be populated only when there is at least one session on this device.
    """

    surface_type: typing_extensions.Annotated[
        typing.Optional[AssistantLogsDeviceInfoLogSurfaceType],
        FieldMetadata(alias="surfaceType"),
        pydantic.Field(
            alias="surfaceType",
            description="This field should be populated only when the device is an Assistant device.",
        ),
    ] = None
    """
    This field should be populated only when the device is an Assistant device.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
