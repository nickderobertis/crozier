

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .policy_request_modification_request_model_modification_model import (
    PolicyRequestModificationRequestModelModificationModel,
)


class PolicyRequestModificationRequestModel(UniversalBaseModel):
    modification_model: PolicyRequestModificationRequestModelModificationModel

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
