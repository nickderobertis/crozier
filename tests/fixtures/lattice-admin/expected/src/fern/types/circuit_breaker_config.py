

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CircuitBreakerConfig(UniversalBaseModel):
    max_connections: typing.Optional[int] = pydantic.Field(default=None)
    """
    Maximum connections
    """

    max_pending_requests: typing.Optional[int] = pydantic.Field(default=None)
    """
    Maximum pending requests
    """

    max_requests: typing.Optional[int] = pydantic.Field(default=None)
    """
    Maximum concurrent requests
    """

    max_retries: typing.Optional[int] = pydantic.Field(default=None)
    """
    Maximum retries
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
