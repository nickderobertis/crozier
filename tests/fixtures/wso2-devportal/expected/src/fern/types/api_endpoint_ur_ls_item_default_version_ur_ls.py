

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ApiEndpointUrLsItemDefaultVersionUrLs(UniversalBaseModel):
    http: typing.Optional[str] = pydantic.Field(default=None)
    """
    HTTP environment default URL
    """

    https: typing.Optional[str] = pydantic.Field(default=None)
    """
    HTTPS environment default URL
    """

    ws: typing.Optional[str] = pydantic.Field(default=None)
    """
    WS environment default URL
    """

    wss: typing.Optional[str] = pydantic.Field(default=None)
    """
    WSS environment default URL
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
