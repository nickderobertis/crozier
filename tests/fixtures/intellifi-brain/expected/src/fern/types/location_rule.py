

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .id_read_only import IdReadOnly
from .label import Label
from .location_rule_conditions import LocationRuleConditions
from .location_rule_parameters import LocationRuleParameters
from .location_rule_type import LocationRuleType
from .rule_enabled import RuleEnabled
from .time_created import TimeCreated
from .time_updated import TimeUpdated
from .url import Url


class LocationRule(UniversalBaseModel):
    conditions: typing.Optional[LocationRuleConditions] = pydantic.Field(default=None)
    """
    Scope of this rule, e.g. moves at or away from a specific location or towards a specific location.
    """

    enabled: typing.Optional[RuleEnabled] = None
    id: typing.Optional[IdReadOnly] = None
    label: typing.Optional[Label] = None
    parameters: typing.Optional[LocationRuleParameters] = None
    time_created: typing.Optional[TimeCreated] = None
    time_updated: typing.Optional[TimeUpdated] = None
    type: typing.Optional[LocationRuleType] = None
    url: typing.Optional[Url] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
