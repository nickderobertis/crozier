

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class WebDavBinding(UniversalBaseModel):
    address: typing.Optional[str] = pydantic.Field(default=None)
    """
    TCP address the server listen on
    """

    port: typing.Optional[int] = pydantic.Field(default=None)
    """
    the port used for serving requests
    """

    enable_https: typing.Optional[bool] = None
    client_auth_type: typing.Optional[int] = pydantic.Field(default=None)
    """
    1 means that client certificate authentication is required in addition to HTTP basic authentication
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
