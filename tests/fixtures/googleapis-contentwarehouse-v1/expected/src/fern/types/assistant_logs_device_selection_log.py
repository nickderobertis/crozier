

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .assistant_logs_all_media_stream_log import AssistantLogsAllMediaStreamLog
from .assistant_logs_default_device_log import AssistantLogsDefaultDeviceLog
from .assistant_logs_default_devices_log import AssistantLogsDefaultDevicesLog
from .assistant_logs_device_info_log import AssistantLogsDeviceInfoLog
from .assistant_logs_device_selection_log_log_data_source import AssistantLogsDeviceSelectionLogLogDataSource
from .assistant_logs_device_selection_result_log import AssistantLogsDeviceSelectionResultLog
from .assistant_logs_device_targeting_test_code import AssistantLogsDeviceTargetingTestCode
from .assistant_logs_input_error_log import AssistantLogsInputErrorLog
from .assistant_logs_media_focus_info_log import AssistantLogsMediaFocusInfoLog
from .assistant_logs_media_focuses_log import AssistantLogsMediaFocusesLog
from .assistant_logs_nearby_devices_log import AssistantLogsNearbyDevicesLog
from .assistant_logs_query_annotation_log import AssistantLogsQueryAnnotationLog


class AssistantLogsDeviceSelectionLog(UniversalBaseModel):
    """
    Contains information logged in target device selection. See go/improve-device-targeting-logging for details. Next Id: 22
    """

    all_default_devices: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantLogsDefaultDeviceLog]],
        FieldMetadata(alias="allDefaultDevices"),
        pydantic.Field(
            alias="allDefaultDevices",
            description="Default settings of all nearby devices Deprecated, use default_devices_log instead.",
        ),
    ] = None
    """
    Default settings of all nearby devices Deprecated, use default_devices_log instead.
    """

    all_media_stream_log: typing_extensions.Annotated[
        typing.Optional[AssistantLogsAllMediaStreamLog],
        FieldMetadata(alias="allMediaStreamLog"),
        pydantic.Field(alias="allMediaStreamLog", description="Logs all active media sessions."),
    ] = None
    """
    Logs all active media sessions.
    """

    counterfactual_device_selection_log: typing_extensions.Annotated[
        typing.Optional["AssistantLogsDeviceSelectionLog"],
        FieldMetadata(alias="counterfactualDeviceSelectionLog"),
        pydantic.Field(
            alias="counterfactualDeviceSelectionLog", description="DeviceSelectionLog for counterfactual logging."
        ),
    ] = None
    """
    DeviceSelectionLog for counterfactual logging.
    """

    default_devices: typing_extensions.Annotated[
        typing.Optional[AssistantLogsDefaultDeviceLog],
        FieldMetadata(alias="defaultDevices"),
        pydantic.Field(
            alias="defaultDevices",
            description="Include default tv and default speaker Deprecated, use all_default_devices below.",
        ),
    ] = None
    """
    Include default tv and default speaker Deprecated, use all_default_devices below.
    """

    default_devices_log: typing_extensions.Annotated[
        typing.Optional[AssistantLogsDefaultDevicesLog],
        FieldMetadata(alias="defaultDevicesLog"),
        pydantic.Field(alias="defaultDevicesLog"),
    ] = None
    devices_str: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="devicesStr"),
        pydantic.Field(
            alias="devicesStr",
            description="Temporaray field for debugging ANDROID_AUTO multi_target_devices punt. This will be removed once we identify the root cause.",
        ),
    ] = None
    """
    Temporaray field for debugging ANDROID_AUTO multi_target_devices punt. This will be removed once we identify the root cause.
    """

    input_error_log: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantLogsInputErrorLog]],
        FieldMetadata(alias="inputErrorLog"),
        pydantic.Field(alias="inputErrorLog"),
    ] = None
    local_device: typing_extensions.Annotated[
        typing.Optional[AssistantLogsDeviceInfoLog],
        FieldMetadata(alias="localDevice"),
        pydantic.Field(
            alias="localDevice",
            description="Now we just log the media sessions on local device Deprecated, use NearbyDevicesLog::LocalDevice instead.",
        ),
    ] = None
    """
    Now we just log the media sessions on local device Deprecated, use NearbyDevicesLog::LocalDevice instead.
    """

    log_data_source: typing_extensions.Annotated[
        typing.Optional[AssistantLogsDeviceSelectionLogLogDataSource],
        FieldMetadata(alias="logDataSource"),
        pydantic.Field(
            alias="logDataSource",
            description="Indicates which library populated the device_selection_log for this query.",
        ),
    ] = None
    """
    Indicates which library populated the device_selection_log for this query.
    """

    media_focus: typing_extensions.Annotated[
        typing.Optional[AssistantLogsMediaFocusInfoLog],
        FieldMetadata(alias="mediaFocus"),
        pydantic.Field(
            alias="mediaFocus",
            description="The Media Focus information. This field should be populated only when there is a Media Focus. Deprecated, use media_focuses below instead.",
        ),
    ] = None
    """
    The Media Focus information. This field should be populated only when there is a Media Focus. Deprecated, use media_focuses below instead.
    """

    media_focuses_log: typing_extensions.Annotated[
        typing.Optional[AssistantLogsMediaFocusesLog],
        FieldMetadata(alias="mediaFocusesLog"),
        pydantic.Field(alias="mediaFocusesLog", description="Media focuses on all devices."),
    ] = None
    """
    Media focuses on all devices.
    """

    nearby_devices_log: typing_extensions.Annotated[
        typing.Optional[AssistantLogsNearbyDevicesLog],
        FieldMetadata(alias="nearbyDevicesLog"),
        pydantic.Field(alias="nearbyDevicesLog", description="All nearby devices and local device."),
    ] = None
    """
    All nearby devices and local device.
    """

    query_annotation: typing_extensions.Annotated[
        typing.Optional[AssistantLogsQueryAnnotationLog],
        FieldMetadata(alias="queryAnnotation"),
        pydantic.Field(
            alias="queryAnnotation",
            description="This should log the query annotation features found in the device, such as the device annotation, the room annotation, and the structure annotation from the query.",
        ),
    ] = None
    """
    This should log the query annotation features found in the device, such as the device annotation, the room annotation, and the structure annotation from the query.
    """

    selection_result: typing_extensions.Annotated[
        typing.Optional[AssistantLogsDeviceSelectionResultLog],
        FieldMetadata(alias="selectionResult"),
        pydantic.Field(alias="selectionResult", description="The result of device selection."),
    ] = None
    """
    The result of device selection.
    """

    test_codes: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantLogsDeviceTargetingTestCode]],
        FieldMetadata(alias="testCodes"),
        pydantic.Field(alias="testCodes"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(AssistantLogsDeviceSelectionLog)
