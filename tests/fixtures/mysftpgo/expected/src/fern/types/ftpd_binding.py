

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class FtpdBinding(UniversalBaseModel):
    address: typing.Optional[str] = pydantic.Field(default=None)
    """
    TCP address the server listen on
    """

    port: typing.Optional[int] = pydantic.Field(default=None)
    """
    the port used for serving requests
    """

    apply_proxy_config: typing.Optional[bool] = pydantic.Field(default=None)
    """
    apply the proxy configuration, if any
    """

    tls_mode: typing.Optional[int] = pydantic.Field(default=None)
    """
    TLS mode:
      * `0` - clear or explicit TLS
      * `1` - explicit TLS required
      * `2` - implicit TLS
    """

    force_passive_ip: typing.Optional[str] = pydantic.Field(default=None)
    """
    External IP address to expose for passive connections
    """

    client_auth_type: typing.Optional[int] = pydantic.Field(default=None)
    """
    1 means that client certificate authentication is required in addition to FTP authentication
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
