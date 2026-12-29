

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RateLimitRequestKey_IpAddress(UniversalBaseModel):
    """
    The partitioning key. Each incoming request belongs to a partition and rate limits are applied per partition. Defaults to partitioning by client IP address
    """

    type: typing.Literal["ip_address"] = "ip_address"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class RateLimitRequestKey_Header(UniversalBaseModel):
    """
    The partitioning key. Each incoming request belongs to a partition and rate limits are applied per partition. Defaults to partitioning by client IP address
    """

    type: typing.Literal["header"] = "header"
    header: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


RateLimitRequestKey = typing_extensions.Annotated[
    typing.Union[RateLimitRequestKey_IpAddress, RateLimitRequestKey_Header], pydantic.Field(discriminator="type")
]
