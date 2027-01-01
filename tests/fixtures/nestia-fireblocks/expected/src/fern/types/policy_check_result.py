

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .policy_rule_check_result import PolicyRuleCheckResult


class PolicyCheckResult(UniversalBaseModel):
    """
    Policy rules validation result
    """

    errors: float = pydantic.Field()
    """
    Number of errors
    """

    result: typing.List[PolicyRuleCheckResult] = pydantic.Field()
    """
    A set of validation results
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
