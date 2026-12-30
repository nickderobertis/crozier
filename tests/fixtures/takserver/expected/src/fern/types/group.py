

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .group_direction import GroupDirection
from .group_type import GroupType


class Group(UniversalBaseModel):
    name: typing.Optional[str] = None
    direction: typing.Optional[GroupDirection] = None
    created: typing.Optional[dt.datetime] = None
    type: typing.Optional[GroupType] = None
    bitpos: typing.Optional[int] = None
    active: typing.Optional[bool] = None
    description: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
