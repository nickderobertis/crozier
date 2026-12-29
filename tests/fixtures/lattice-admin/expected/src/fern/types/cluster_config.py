

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .circuit_breaker_config import CircuitBreakerConfig
from .cluster_config_load_balancer import ClusterConfigLoadBalancer
from .cluster_config_type import ClusterConfigType
from .endpoint_config import EndpointConfig
from .health_check_config import HealthCheckConfig


class ClusterConfig(UniversalBaseModel):
    name: str = pydantic.Field()
    """
    Cluster name
    """

    type: typing.Optional[ClusterConfigType] = pydantic.Field(default=None)
    """
    Cluster type
    """

    load_balancer: typing.Optional[ClusterConfigLoadBalancer] = pydantic.Field(default=None)
    """
    Load balancing algorithm
    """

    connect_timeout: typing.Optional[str] = pydantic.Field(default=None)
    """
    Connection timeout (e.g., "5s")
    """

    endpoints: typing.Optional[typing.List[EndpointConfig]] = None
    health_check: typing.Optional[HealthCheckConfig] = None
    circuit_breaker: typing.Optional[CircuitBreakerConfig] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
