

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .tag_response import TagResponse


class ListComponentResponse(UniversalBaseModel):
    id: typing.Optional[str] = None
    name: typing.Optional[str] = None
    description: typing.Optional[str] = None
    liked_by_count: typing.Optional[int] = None
    liked_by_user: typing.Optional[bool] = None
    is_component: typing.Optional[bool] = None
    metadata: typing.Optional[typing.Dict[str, typing.Any]] = None
    user_created: typing.Optional[typing.Dict[str, typing.Any]] = None
    tags: typing.Optional[typing.List[TagResponse]] = None
    downloads_count: typing.Optional[int] = None
    last_tested_version: typing.Optional[str] = None
    private: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
