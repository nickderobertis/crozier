

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .simple_user import SimpleUser


class MinimalRepository(UniversalBaseModel):
    id: typing.Optional[int] = None
    node_id: typing.Optional[str] = None
    name: typing.Optional[str] = None
    full_name: typing.Optional[str] = None
    owner: typing.Optional[SimpleUser] = None
    private: typing.Optional[bool] = None
    html_url: typing.Optional[str] = None
    url: typing.Optional[str] = None
    description: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
