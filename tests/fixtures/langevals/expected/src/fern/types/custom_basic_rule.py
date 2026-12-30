

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .custom_basic_rule_field import CustomBasicRuleField
from .custom_basic_rule_rule import CustomBasicRuleRule


class CustomBasicRule(UniversalBaseModel):
    field: typing.Optional[CustomBasicRuleField] = None
    rule: CustomBasicRuleRule
    value: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
