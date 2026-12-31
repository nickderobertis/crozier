

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class IpEntry(UniversalBaseModel):
    description: typing.Optional[str] = None
    address: typing.Optional[str] = pydantic.Field(default=None)
    """
    A single IP address or a set of address using CIDR notation  IP: a.b.c.d where 0 <= [a,b,c,d] <= 255 CIDR: a.b.c.d/e where 0 <= [a,b,c,d] <= 255, and 0 <= e <= 32
    """

    ports: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    List of ports or port ranges
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
