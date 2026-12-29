

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .pending_deployment_reviewers_item_type import PendingDeploymentReviewersItemType
from .simple_user import SimpleUser


class PendingDeploymentReviewersItem(UniversalBaseModel):
    type: typing.Optional[PendingDeploymentReviewersItemType] = None
    reviewer: typing.Optional[SimpleUser] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
