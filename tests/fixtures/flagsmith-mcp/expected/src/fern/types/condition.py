

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .condition_operator_enum import ConditionOperatorEnum


class Condition(UniversalBaseModel):
    id: typing.Optional[int] = None
    operator: ConditionOperatorEnum
    property: typing.Optional[str] = None
    value: typing.Optional[str] = None
    description: typing.Optional[str] = None
    delete: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
