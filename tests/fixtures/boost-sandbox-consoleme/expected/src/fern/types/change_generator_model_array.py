

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .change_generator_model_array_changes_item import ChangeGeneratorModelArrayChangesItem


class ChangeGeneratorModelArray(UniversalBaseModel):
    changes: typing.List[ChangeGeneratorModelArrayChangesItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
