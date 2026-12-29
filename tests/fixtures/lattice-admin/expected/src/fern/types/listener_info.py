

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .listener_info_protocol import ListenerInfoProtocol


class ListenerInfo(UniversalBaseModel):
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Listener name
    """

    address: typing.Optional[str] = pydantic.Field(default=None)
    """
    Bind address
    """

    port: typing.Optional[int] = pydantic.Field(default=None)
    """
    Bind port
    """

    protocol: typing.Optional[ListenerInfoProtocol] = pydantic.Field(default=None)
    """
    Protocol
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
