

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .rules_response_inner import RulesResponseInner


class Rules(UniversalBaseModel):
    """
    The rules in the organization's policy.
    """

    count: typing.Optional[int] = pydantic.Field(default=None)
    """
    The number of rules in the policy.
    """

    result: typing.Optional[typing.List[RulesResponseInner]] = pydantic.Field(default=None)
    """
    The list of rules in the policy.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
