

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ip_address_kinds import IpAddressKinds


class IpAddress(UniversalBaseModel):
    """
    Can be either a Ipv4 or Ipv6 Address containing information about static, dynamic or fixed ip addresses
    """

    kind: typing.Optional[IpAddressKinds] = None
    address: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
