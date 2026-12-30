

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .total_count_object import TotalCountObject


class TotalCount(UniversalBaseModel):
    object: TotalCountObject = pydantic.Field()
    """
    String representing the object's type. Objects of the same type share the same value.
    """

    total_count: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
