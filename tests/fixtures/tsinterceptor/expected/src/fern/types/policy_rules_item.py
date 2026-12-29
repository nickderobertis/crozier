

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .policy_rules_item_conditions import PolicyRulesItemConditions
from .policy_rules_item_type import PolicyRulesItemType


class PolicyRulesItem(UniversalBaseModel):
    type: typing.Optional[PolicyRulesItemType] = None
    conditions: typing.Optional[PolicyRulesItemConditions] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
