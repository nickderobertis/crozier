

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Stats(UniversalBaseModel):
    total_connections: typing.Optional[int] = pydantic.Field(default=None)
    """
    Total connections received
    """

    active_connections: typing.Optional[int] = pydantic.Field(default=None)
    """
    Currently active connections
    """

    total_requests: typing.Optional[int] = pydantic.Field(default=None)
    """
    Total requests processed
    """

    success_count: typing.Optional[int] = pydantic.Field(default=None)
    """
    Successful requests
    """

    error_count: typing.Optional[int] = pydantic.Field(default=None)
    """
    Failed requests
    """

    bytes_sent: typing.Optional[int] = pydantic.Field(default=None)
    """
    Total bytes sent
    """

    bytes_received: typing.Optional[int] = pydantic.Field(default=None)
    """
    Total bytes received
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
