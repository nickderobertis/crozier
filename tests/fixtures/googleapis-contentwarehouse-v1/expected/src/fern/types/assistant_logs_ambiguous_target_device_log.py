

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_logs_ambiguous_target_device_log_punt_info_log import AssistantLogsAmbiguousTargetDeviceLogPuntInfoLog
from .assistant_logs_device_info_log import AssistantLogsDeviceInfoLog


class AssistantLogsAmbiguousTargetDeviceLog(UniversalBaseModel):
    """
    This message logs details on ambiguous device targeting logic. 1. It first takes a list of ambiguous devices 2. Then applies two filters: structure filter and playability filter. 3. If more than one device remains, it tiggers DeviceSelectionDialog to let the user pick one device.
    """

    ambiguous_device_index: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="ambiguousDeviceIndex"),
        pydantic.Field(
            alias="ambiguousDeviceIndex",
            description="Device index of the initial ambiguous devices. The device index in this message is consistent with the device index in DeviceInfoLog. It would be used to track more detailed information of a device if needed.",
        ),
    ] = None
    """
    Device index of the initial ambiguous devices. The device index in this message is consistent with the device index in DeviceInfoLog. It would be used to track more detailed information of a device if needed.
    """

    devices_after_promoters: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantLogsDeviceInfoLog]],
        FieldMetadata(alias="devicesAfterPromoters"),
        pydantic.Field(
            alias="devicesAfterPromoters",
            description="DeviceInfo for devices after the filters and promoters. - When device targeting is only configured for single target, these are ambiguous devices that would have been the output of Lumos. Downstream may perform extra check before disambiguation dialog. For example, Media Initiation checks playability for devices. The output here is before the check. - When configured for multi-target, these are just the target devices. For privacy consideration, we may only log device id field inside.",
        ),
    ] = None
    """
    DeviceInfo for devices after the filters and promoters. - When device targeting is only configured for single target, these are ambiguous devices that would have been the output of Lumos. Downstream may perform extra check before disambiguation dialog. For example, Media Initiation checks playability for devices. The output here is before the check. - When configured for multi-target, these are just the target devices. For privacy consideration, we may only log device id field inside.
    """

    final_target_device: typing_extensions.Annotated[
        typing.Optional[AssistantLogsDeviceInfoLog],
        FieldMetadata(alias="finalTargetDevice"),
        pydantic.Field(
            alias="finalTargetDevice",
            description="the final targeted device selected by playability filter or DeviceSelectionDialog",
        ),
    ] = None
    """
    the final targeted device selected by playability filter or DeviceSelectionDialog
    """

    playability_filtered_devices_index: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="playabilityFilteredDevicesIndex"),
        pydantic.Field(
            alias="playabilityFilteredDevicesIndex", description="Device index of the devices after playability filter"
        ),
    ] = None
    """
    Device index of the devices after playability filter
    """

    punt_info_log: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantLogsAmbiguousTargetDeviceLogPuntInfoLog]],
        FieldMetadata(alias="puntInfoLog"),
        pydantic.Field(
            alias="puntInfoLog",
            description="When there is no qualified devices after playability check, it would populate punt_info below. If all devices are filtered out for the same reason, there would only be one item. Otherwise, there will be multiple items.",
        ),
    ] = None
    """
    When there is no qualified devices after playability check, it would populate punt_info below. If all devices are filtered out for the same reason, there would only be one item. Otherwise, there will be multiple items.
    """

    structure_filtered_device_index: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="structureFilteredDeviceIndex"),
        pydantic.Field(
            alias="structureFilteredDeviceIndex", description="Device index of the devices after structure filter"
        ),
    ] = None
    """
    Device index of the devices after structure filter
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
