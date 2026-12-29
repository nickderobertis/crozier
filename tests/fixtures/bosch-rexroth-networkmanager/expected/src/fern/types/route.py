

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Route(UniversalBaseModel):
    """
    Ip route
    """

    destination: typing.Optional[str] = pydantic.Field(default=None)
    """
    Destination of route
    """

    gateway: typing.Optional[str] = pydantic.Field(default=None)
    """
    Gateway of route
    """

    protocol: typing.Optional[str] = pydantic.Field(default=None)
    """
    Protocol of route, e.g. dhcp, static, kernel
    """

    scope: typing.Optional[str] = None
    prefsrc: typing.Optional[str] = None
    metric: typing.Optional[int] = pydantic.Field(default=None)
    """
    Metric of route
    """

    flags: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Flags of the route
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
