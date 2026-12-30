

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .policy_rule_request import PolicyRuleRequest


class PatchedPolicyRequest(UniversalBaseModel):
    name: typing.Optional[str] = None
    active: typing.Optional[bool] = None
    rules: typing.Optional[typing.List[PolicyRuleRequest]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
