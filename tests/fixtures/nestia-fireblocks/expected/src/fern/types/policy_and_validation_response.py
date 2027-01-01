

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .policy_response import PolicyResponse
from .policy_validation import PolicyValidation


class PolicyAndValidationResponse(UniversalBaseModel):
    """
    Policy validation
    """

    policy: PolicyResponse
    validation: PolicyValidation

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
