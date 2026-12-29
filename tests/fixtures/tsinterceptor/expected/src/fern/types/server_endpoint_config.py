

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .server_endpoint_config_mode import ServerEndpointConfigMode


class ServerEndpointConfig(UniversalBaseModel):
    mode: typing.Optional[ServerEndpointConfigMode] = None
    host: typing.Optional[str] = None
    port: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
