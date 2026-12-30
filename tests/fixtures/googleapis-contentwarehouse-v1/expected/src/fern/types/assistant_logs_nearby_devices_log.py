

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_logs_device_info_log import AssistantLogsDeviceInfoLog


class AssistantLogsNearbyDevicesLog(UniversalBaseModel):
    device_arbitration_creation_timestamp_ms: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="deviceArbitrationCreationTimestampMs"),
        pydantic.Field(
            alias="deviceArbitrationCreationTimestampMs",
            description="The timestamp that DeviceArbitration is created in milliseconds.",
        ),
    ] = None
    """
    The timestamp that DeviceArbitration is created in milliseconds.
    """

    device_targeting_input_creation_timestamp_ms: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="deviceTargetingInputCreationTimestampMs"),
        pydantic.Field(
            alias="deviceTargetingInputCreationTimestampMs",
            description="The timestamp that DeviceTargetingInput is built in milliseconds.",
        ),
    ] = None
    """
    The timestamp that DeviceTargetingInput is built in milliseconds.
    """

    eliminated_by_further_distance: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="eliminatedByFurtherDistance"),
        pydantic.Field(alias="eliminatedByFurtherDistance"),
    ] = None
    eliminated_by_local_closest: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="eliminatedByLocalClosest"),
        pydantic.Field(alias="eliminatedByLocalClosest"),
    ] = None
    eliminated_by_unknown_different_room: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="eliminatedByUnknownDifferentRoom"),
        pydantic.Field(alias="eliminatedByUnknownDifferentRoom"),
    ] = None
    eliminated_by_unregistered_device: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="eliminatedByUnregisteredDevice"),
        pydantic.Field(alias="eliminatedByUnregisteredDevice"),
    ] = None
    local_device: typing_extensions.Annotated[
        typing.Optional[AssistantLogsDeviceInfoLog],
        FieldMetadata(alias="localDevice"),
        pydantic.Field(alias="localDevice"),
    ] = None
    nearby_devices: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantLogsDeviceInfoLog]],
        FieldMetadata(alias="nearbyDevices"),
        pydantic.Field(alias="nearbyDevices"),
    ] = None
    num_closest_devices: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="numClosestDevices"), pydantic.Field(alias="numClosestDevices")
    ] = None
    num_equally_close_devices: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numEquallyCloseDevices"),
        pydantic.Field(alias="numEquallyCloseDevices"),
    ] = None
    num_further_devices: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="numFurtherDevices"), pydantic.Field(alias="numFurtherDevices")
    ] = None
    num_hearing_devices: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="numHearingDevices"), pydantic.Field(alias="numHearingDevices")
    ] = None
    num_unknown_distance_devices: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numUnknownDistanceDevices"),
        pydantic.Field(alias="numUnknownDistanceDevices"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
