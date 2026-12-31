

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .verification_policy_constraint import VerificationPolicyConstraint


class VerificationPolicyInput(UniversalBaseModel):
    id: typing.Optional[str] = None
    name: str
    description: str
    constraints: typing.Optional[typing.List[VerificationPolicyConstraint]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
