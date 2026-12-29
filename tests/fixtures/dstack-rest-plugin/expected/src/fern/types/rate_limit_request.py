

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .rate_limit_request_key import RateLimitRequestKey


class RateLimitRequest(UniversalBaseModel):
    prefix: typing.Optional[str] = pydantic.Field(default=None)
    """
    URL path prefix to which this limit is applied. If an incoming request matches several prefixes, the longest prefix is applied
    """

    key: typing.Optional[RateLimitRequestKey] = pydantic.Field(default=None)
    """
    The partitioning key. Each incoming request belongs to a partition and rate limits are applied per partition. Defaults to partitioning by client IP address
    """

    rps: float = pydantic.Field()
    """
    Max allowed number of requests per second. Requests are tracked at millisecond granularity. For example, `rps: 10` means at most 1 request per 100ms
    """

    burst: typing.Optional[int] = pydantic.Field(default=None)
    """
    Max number of requests that can be passed to the service ahead of the rate limit
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
