

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class DiscordV1Image(UniversalBaseModel):
    id: typing.Optional[str] = None
    url: typing.Optional[str] = None
    proxy_url: typing.Optional[str] = None
    alt: typing.Optional[str] = None
    author_name: typing.Optional[str] = None
    timestamp: typing.Optional[str] = None
    width: typing.Optional[int] = None
    height: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
