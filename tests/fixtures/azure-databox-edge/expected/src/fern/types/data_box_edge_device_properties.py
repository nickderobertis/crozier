

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .data_box_edge_device_properties_configured_role_types_item import (
    DataBoxEdgeDevicePropertiesConfiguredRoleTypesItem,
)
from .data_box_edge_device_properties_data_box_edge_device_status import (
    DataBoxEdgeDevicePropertiesDataBoxEdgeDeviceStatus,
)
from .data_box_edge_device_properties_device_type import DataBoxEdgeDevicePropertiesDeviceType


class DataBoxEdgeDeviceProperties(UniversalBaseModel):
    """
    The properties of the Data Box Edge/Gateway device.
    """

    configured_role_types: typing_extensions.Annotated[
        typing.Optional[typing.List[DataBoxEdgeDevicePropertiesConfiguredRoleTypesItem]],
        FieldMetadata(alias="configuredRoleTypes"),
        pydantic.Field(alias="configuredRoleTypes", description="Type of compute roles configured."),
    ] = None
    """
    Type of compute roles configured.
    """

    culture: typing.Optional[str] = pydantic.Field(default=None)
    """
    The Data Box Edge/Gateway device culture.
    """

    data_box_edge_device_status: typing_extensions.Annotated[
        typing.Optional[DataBoxEdgeDevicePropertiesDataBoxEdgeDeviceStatus],
        FieldMetadata(alias="dataBoxEdgeDeviceStatus"),
        pydantic.Field(alias="dataBoxEdgeDeviceStatus", description="The status of the Data Box Edge/Gateway device."),
    ] = None
    """
    The status of the Data Box Edge/Gateway device.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    The Description of the Data Box Edge/Gateway device.
    """

    device_hcs_version: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="deviceHcsVersion"),
        pydantic.Field(
            alias="deviceHcsVersion", description="The device software version number of the device (eg: 1.2.18105.6)."
        ),
    ] = None
    """
    The device software version number of the device (eg: 1.2.18105.6).
    """

    device_local_capacity: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="deviceLocalCapacity"),
        pydantic.Field(
            alias="deviceLocalCapacity", description="The Data Box Edge/Gateway device local capacity in MB."
        ),
    ] = None
    """
    The Data Box Edge/Gateway device local capacity in MB.
    """

    device_model: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="deviceModel"),
        pydantic.Field(alias="deviceModel", description="The Data Box Edge/Gateway device model."),
    ] = None
    """
    The Data Box Edge/Gateway device model.
    """

    device_software_version: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="deviceSoftwareVersion"),
        pydantic.Field(alias="deviceSoftwareVersion", description="The Data Box Edge/Gateway device software version."),
    ] = None
    """
    The Data Box Edge/Gateway device software version.
    """

    device_type: typing_extensions.Annotated[
        typing.Optional[DataBoxEdgeDevicePropertiesDeviceType],
        FieldMetadata(alias="deviceType"),
        pydantic.Field(alias="deviceType", description="The type of the Data Box Edge/Gateway device."),
    ] = None
    """
    The type of the Data Box Edge/Gateway device.
    """

    friendly_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="friendlyName"),
        pydantic.Field(alias="friendlyName", description="The Data Box Edge/Gateway device name."),
    ] = None
    """
    The Data Box Edge/Gateway device name.
    """

    model_description: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="modelDescription"),
        pydantic.Field(
            alias="modelDescription", description="The description of the Data Box Edge/Gateway device model."
        ),
    ] = None
    """
    The description of the Data Box Edge/Gateway device model.
    """

    serial_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="serialNumber"),
        pydantic.Field(alias="serialNumber", description="The Serial Number of Data Box Edge/Gateway device."),
    ] = None
    """
    The Serial Number of Data Box Edge/Gateway device.
    """

    time_zone: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="timeZone"),
        pydantic.Field(alias="timeZone", description="The Data Box Edge/Gateway device timezone."),
    ] = None
    """
    The Data Box Edge/Gateway device timezone.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
