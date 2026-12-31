

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .label import Label
from .location_rule_parameters import LocationRuleParameters
from .location_rule_type import LocationRuleType
from .location_rule_update_conditions import LocationRuleUpdateConditions
from .rule_enabled import RuleEnabled


class LocationRuleUpdate(UniversalBaseModel):
    conditions: typing.Optional[LocationRuleUpdateConditions] = pydantic.Field(default=None)
    """
    Scope of this rule, e.g. moves at or away from a specific location or towards a specific location. The `from_location` is mandatory. The `to_location` is either mandatory, optional or not allowed depending on rule type.
    """

    enabled: typing.Optional[RuleEnabled] = None
    label: typing.Optional[Label] = None
    parameters: typing.Optional[LocationRuleParameters] = None
    type: typing.Optional[LocationRuleType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
