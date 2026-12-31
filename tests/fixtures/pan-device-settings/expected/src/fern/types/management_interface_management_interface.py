

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .management_interface_management_interface_mgmt_type import ManagementInterfaceManagementInterfaceMgmtType
from .management_interface_management_interface_permitted_ip_item import (
    ManagementInterfaceManagementInterfacePermittedIpItem,
)
from .management_interface_management_interface_service import ManagementInterfaceManagementInterfaceService
from .management_interface_management_interface_speed_duplex import ManagementInterfaceManagementInterfaceSpeedDuplex


class ManagementInterfaceManagementInterface(UniversalBaseModel):
    speed_duplex: typing.Optional[ManagementInterfaceManagementInterfaceSpeedDuplex] = pydantic.Field(default=None)
    """
    Speed and duplex
    """

    mtu: typing.Optional[int] = pydantic.Field(default=None)
    """
    MTU
    """

    ip_address: typing.Optional[str] = pydantic.Field(default=None)
    """
    IP address
    """

    netmask: typing.Optional[str] = pydantic.Field(default=None)
    """
    Netmask
    """

    default_gateway: typing.Optional[str] = pydantic.Field(default=None)
    """
    Default gateway
    """

    mgmt_type: typing.Optional[ManagementInterfaceManagementInterfaceMgmtType] = pydantic.Field(default=None)
    """
    IP type
    """

    service: typing.Optional[ManagementInterfaceManagementInterfaceService] = pydantic.Field(default=None)
    """
    Network services
    """

    permitted_ip: typing.Optional[typing.List[ManagementInterfaceManagementInterfacePermittedIpItem]] = pydantic.Field(
        default=None
    )
    """
    Permitting IP addresses
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
