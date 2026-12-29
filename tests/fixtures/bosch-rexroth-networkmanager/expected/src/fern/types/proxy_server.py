

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ProxyServer(UniversalBaseModel):
    protocol: typing.Optional[str] = pydantic.Field(default=None)
    """
    http or https
    """

    host: typing.Optional[str] = pydantic.Field(default=None)
    """
    Proxy hyperlink or ip address
    """

    port: typing.Optional[int] = pydantic.Field(default=None)
    """
    Proxy port
    """

    authentication: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Enable/disable proxy authentication
    """

    username: typing.Optional[str] = pydantic.Field(default=None)
    """
    Proxy authentication user's name or login
    """

    password: typing.Optional[str] = pydantic.Field(default=None)
    """
    Proxy authentication password
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
