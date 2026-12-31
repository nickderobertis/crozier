

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .endpoint_request_method import EndpointRequestMethod


class EndpointRequest(UniversalBaseModel):
    url: str
    method: typing.Optional[EndpointRequestMethod] = None
    headers: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    timeout: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
