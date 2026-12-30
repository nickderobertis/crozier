

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .grpc_health_check import GrpcHealthCheck
from .http_health_check import HttpHealthCheck
from .tcp_health_check import TcpHealthCheck


class HealthCheckConfig(UniversalBaseModel):
    timeout: typing.Optional[str] = pydantic.Field(default=None)
    """
    Health check timeout
    """

    interval: typing.Optional[str] = pydantic.Field(default=None)
    """
    Health check interval
    """

    unhealthy_threshold: typing.Optional[int] = pydantic.Field(default=None)
    """
    Failures before marking unhealthy
    """

    healthy_threshold: typing.Optional[int] = pydantic.Field(default=None)
    """
    Successes before marking healthy
    """

    http: typing.Optional[HttpHealthCheck] = None
    grpc: typing.Optional[GrpcHealthCheck] = None
    tcp: typing.Optional[TcpHealthCheck] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
