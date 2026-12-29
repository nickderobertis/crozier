

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .policy_request_modification_response_model_action_results_item import (
    PolicyRequestModificationResponseModelActionResultsItem,
)


class PolicyRequestModificationResponseModel(UniversalBaseModel):
    errors: typing.Optional[int] = None
    action_results: typing.Optional[typing.List[PolicyRequestModificationResponseModelActionResultsItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
