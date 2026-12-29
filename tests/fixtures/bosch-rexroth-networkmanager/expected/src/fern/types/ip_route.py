

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class IpRoute(UniversalBaseModel):
    """
    Presents an IP route rule
    """

    destination: str = pydantic.Field()
    """
    Destination address or address space (CIDR Notation) for which this route is used. Default route is written as 0.0.0.0/0
    """

    gateway: str = pydantic.Field()
    """
    Gateway which will be used to connect to the target network
    """

    metric: typing.Optional[int] = pydantic.Field(default=None)
    """
    (optional) Metric indicates the associated cost of using the indicated route
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
