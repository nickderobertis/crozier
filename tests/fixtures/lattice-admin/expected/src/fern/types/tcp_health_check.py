

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class TcpHealthCheck(UniversalBaseModel):
    send: typing.Optional[str] = pydantic.Field(default=None)
    """
    Data to send (base64 encoded)
    """

    receive: typing.Optional[str] = pydantic.Field(default=None)
    """
    Expected response (base64 encoded)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
