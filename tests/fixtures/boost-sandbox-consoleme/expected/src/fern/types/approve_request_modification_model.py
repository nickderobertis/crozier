

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .approve_request_modification_model_policy_request_changes_item import (
    ApproveRequestModificationModelPolicyRequestChangesItem,
)
from .request_modification_base_model import RequestModificationBaseModel


class ApproveRequestModificationModel(RequestModificationBaseModel):
    policy_request_changes: typing.Optional[typing.List[ApproveRequestModificationModelPolicyRequestChangesItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
