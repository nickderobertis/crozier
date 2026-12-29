

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .filter import Filter


class Field(UniversalBaseModel):
    path: typing.List[str]
    id: typing.Optional[str] = None
    purpose: typing.Optional[str] = None
    name: typing.Optional[str] = None
    filter: typing.Optional[Filter] = None
    optional: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(Field)
