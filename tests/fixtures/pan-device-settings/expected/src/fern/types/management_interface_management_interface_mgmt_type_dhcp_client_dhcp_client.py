

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ManagementInterfaceManagementInterfaceMgmtTypeDhcpClientDhcpClient(UniversalBaseModel):
    send_hostname: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Send hostname
    """

    send_client_id: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Send client ID
    """

    accept_dhcp_hostname: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Accept DHCP server provided hostname
    """

    accept_dhcp_domain: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Accept DHCP server provided domain name
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
