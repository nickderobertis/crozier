

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class VipServiceInfo(UniversalBaseModel):
    """
    An information summary for a Service.

    Each Service has a unique name within the tailnet, one IPv4 and one IPv6 address, optional comment, list of ports,
    and optional tags.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The unique name of the Service.
    """

    addrs: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The IP addresses assigned to the Service: the IPv4 followed by the IPv6.
    """

    comment: typing.Optional[str] = pydantic.Field(default=None)
    """
    An optional comment for the Service.
    """

    ports: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    A list of protocol:port pairs to be exposed by the Service.
    
    The only supported protocol is "tcp" at this time. "do-not-validate" can be used to skip validation.
    """

    tags: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    A list of optional tags associated with the Service.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
