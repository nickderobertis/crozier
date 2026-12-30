

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .policy_rule_condition_request import PolicyRuleConditionRequest


class PolicyRuleRequest(UniversalBaseModel):
    name: str
    effect: str = pydantic.Field()
    """
    * `allow` - allow
    * `deny` - deny
    """

    resource: str = pydantic.Field()
    """
    Resource pattern (regex supported)
    """

    actions: typing.List[str]
    condition: PolicyRuleConditionRequest

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
