

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .dhcp_overrides import DhcpOverrides


class InterfaceConfigurationDhcpOverrides(UniversalBaseModel):
    ipv4: typing.Optional[DhcpOverrides] = None
    ipv6: typing.Optional[DhcpOverrides] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
