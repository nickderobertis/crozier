

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .policy_rule_check_result_status import PolicyRuleCheckResultStatus
from .policy_rule_error import PolicyRuleError


class PolicyRuleCheckResult(UniversalBaseModel):
    """
    The rule validation result
    """

    index: float = pydantic.Field()
    """
    Rule index number in the policy
    """

    status: PolicyRuleCheckResultStatus = pydantic.Field()
    """
    Validation status
    """

    errors: typing.List[PolicyRuleError] = pydantic.Field()
    """
    A set of rule validation error objects
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
