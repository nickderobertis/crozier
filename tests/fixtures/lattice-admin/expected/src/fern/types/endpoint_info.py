

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class EndpointInfo(UniversalBaseModel):
    address: typing.Optional[str] = pydantic.Field(default=None)
    """
    Endpoint address
    """

    port: typing.Optional[int] = pydantic.Field(default=None)
    """
    Endpoint port
    """

    healthy: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether endpoint is healthy
    """

    weight: typing.Optional[int] = pydantic.Field(default=None)
    """
    Endpoint weight
    """

    active_requests: typing.Optional[int] = pydantic.Field(default=None)
    """
    Currently active requests
    """

    total_requests: typing.Optional[int] = pydantic.Field(default=None)
    """
    Total requests processed
    """

    total_failures: typing.Optional[int] = pydantic.Field(default=None)
    """
    Total failed requests
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
