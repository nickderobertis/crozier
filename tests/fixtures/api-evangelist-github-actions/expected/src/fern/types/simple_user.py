

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SimpleUser(UniversalBaseModel):
    login: typing.Optional[str] = None
    id: typing.Optional[int] = None
    node_id: typing.Optional[str] = None
    avatar_url: typing.Optional[str] = None
    url: typing.Optional[str] = None
    html_url: typing.Optional[str] = None
    type: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
