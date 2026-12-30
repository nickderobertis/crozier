

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ClusterInfo(UniversalBaseModel):
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Cluster name
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    Cluster type
    """

    load_balancer: typing.Optional[str] = pydantic.Field(default=None)
    """
    Load balancing algorithm
    """

    endpoint_count: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of endpoints
    """

    healthy_count: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of healthy endpoints
    """

    total_requests: typing.Optional[int] = pydantic.Field(default=None)
    """
    Total requests processed
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
