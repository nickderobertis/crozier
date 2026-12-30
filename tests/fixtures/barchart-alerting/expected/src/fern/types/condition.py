

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .condition_templates import ConditionTemplates
from .operator import Operator
from .property import Property


class Condition(UniversalBaseModel):
    condition_id: typing.Optional[str] = None
    name: typing.Optional[str] = None
    operator: typing.Optional[Operator] = None
    property: typing.Optional[Property] = None
    templates: typing.Optional[ConditionTemplates] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
