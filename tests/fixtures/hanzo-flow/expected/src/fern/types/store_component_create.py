

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class StoreComponentCreate(UniversalBaseModel):
    name: str
    description: typing.Optional[str] = None
    data: typing.Dict[str, typing.Any]
    tags: typing.Optional[typing.List[str]] = None
    parent: typing.Optional[str] = None
    is_component: typing.Optional[bool] = None
    last_tested_version: typing.Optional[str] = None
    private: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
