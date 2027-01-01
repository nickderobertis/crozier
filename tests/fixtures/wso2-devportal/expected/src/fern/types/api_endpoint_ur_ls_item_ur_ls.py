

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ApiEndpointUrLsItemUrLs(UniversalBaseModel):
    http: typing.Optional[str] = pydantic.Field(default=None)
    """
    HTTP environment URL
    """

    https: typing.Optional[str] = pydantic.Field(default=None)
    """
    HTTPS environment URL
    """

    ws: typing.Optional[str] = pydantic.Field(default=None)
    """
    WS environment URL
    """

    wss: typing.Optional[str] = pydantic.Field(default=None)
    """
    WSS environment URL
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
