

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .mobile_version_policies import MobileVersionPolicies
from .mobile_version_policies_update_response_message import MobileVersionPoliciesUpdateResponseMessage


class MobileVersionPoliciesUpdateResponse(UniversalBaseModel):
    message: MobileVersionPoliciesUpdateResponseMessage
    data: MobileVersionPolicies

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
