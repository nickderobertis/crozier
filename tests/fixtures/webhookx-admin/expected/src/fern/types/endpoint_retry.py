

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .endpoint_retry_config import EndpointRetryConfig
from .endpoint_retry_strategy import EndpointRetryStrategy


class EndpointRetry(UniversalBaseModel):
    strategy: typing.Optional[EndpointRetryStrategy] = None
    config: typing.Optional[EndpointRetryConfig] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
