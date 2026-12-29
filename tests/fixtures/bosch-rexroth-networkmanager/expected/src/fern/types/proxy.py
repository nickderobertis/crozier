

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .proxy_server import ProxyServer


class Proxy(UniversalBaseModel):
    http: ProxyServer
    https: ProxyServer
    enabled: bool = pydantic.Field()
    """
    Enable/disable proxy usage
    """

    bypass: typing.Optional[str] = pydantic.Field(default=None)
    """
    Comma separated list of hosts to bypass proxy settings
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
