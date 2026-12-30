

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .io_t_device_info import IoTDeviceInfo
from .io_t_role_properties_host_platform import IoTRolePropertiesHostPlatform
from .io_t_role_properties_role_status import IoTRolePropertiesRoleStatus
from .mount_point_map import MountPointMap


class IoTRoleProperties(UniversalBaseModel):
    """
    IoT role properties.
    """

    host_platform: typing_extensions.Annotated[
        IoTRolePropertiesHostPlatform,
        FieldMetadata(alias="hostPlatform"),
        pydantic.Field(alias="hostPlatform", description="Host OS supported by the IoT role."),
    ]
    """
    Host OS supported by the IoT role.
    """

    io_t_device_details: typing_extensions.Annotated[
        IoTDeviceInfo, FieldMetadata(alias="ioTDeviceDetails"), pydantic.Field(alias="ioTDeviceDetails")
    ]
    io_t_edge_device_details: typing_extensions.Annotated[
        IoTDeviceInfo, FieldMetadata(alias="ioTEdgeDeviceDetails"), pydantic.Field(alias="ioTEdgeDeviceDetails")
    ]
    role_status: typing_extensions.Annotated[
        IoTRolePropertiesRoleStatus,
        FieldMetadata(alias="roleStatus"),
        pydantic.Field(alias="roleStatus", description="Role status."),
    ]
    """
    Role status.
    """

    share_mappings: typing_extensions.Annotated[
        typing.Optional[typing.List[MountPointMap]],
        FieldMetadata(alias="shareMappings"),
        pydantic.Field(alias="shareMappings", description="Mount points of shares in role(s)."),
    ] = None
    """
    Mount points of shares in role(s).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
