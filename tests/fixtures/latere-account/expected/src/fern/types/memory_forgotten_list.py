

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .memory_forgotten_list_forgotten_item import MemoryForgottenListForgottenItem


class MemoryForgottenList(UniversalBaseModel):
    forgotten: typing.List[MemoryForgottenListForgottenItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
