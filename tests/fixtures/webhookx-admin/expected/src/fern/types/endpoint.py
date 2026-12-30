

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .endpoint_request import EndpointRequest
from .endpoint_retry import EndpointRetry
from .metadata import Metadata
from .rate_limit import RateLimit


class Endpoint(UniversalBaseModel):
    id: typing.Optional[str] = None
    name: typing.Optional[str] = None
    description: typing.Optional[str] = None
    enabled: typing.Optional[bool] = None
    request: typing.Optional[EndpointRequest] = None
    retry: typing.Optional[EndpointRetry] = None
    events: typing.Optional[typing.List[str]] = None
    metadata: typing.Optional[Metadata] = None
    rate_limit: typing.Optional[RateLimit] = None
    created_at: typing.Optional[int] = None
    updated_at: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
