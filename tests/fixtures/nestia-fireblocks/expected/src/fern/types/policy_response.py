

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .policy_metadata import PolicyMetadata
from .policy_rule import PolicyRule


class PolicyResponse(UniversalBaseModel):
    """
    Response object for policy operations
    """

    rules: typing.List[PolicyRule] = pydantic.Field()
    """
    A set of policy rules
    """

    metadata: PolicyMetadata

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
