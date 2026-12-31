

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .move_ability import MoveAbility
from .move_struct_field import MoveStructField
from .move_struct_generic_type_params import MoveStructGenericTypeParams


class MoveStruct(UniversalBaseModel):
    name: str
    is_native: bool
    abilities: typing.List[MoveAbility]
    generic_type_params: typing.List[MoveStructGenericTypeParams]
    fields: typing.List[MoveStructField]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
