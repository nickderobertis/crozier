

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .pending_deployment_environment import PendingDeploymentEnvironment
from .pending_deployment_reviewers_item import PendingDeploymentReviewersItem


class PendingDeployment(UniversalBaseModel):
    environment: typing.Optional[PendingDeploymentEnvironment] = None
    wait_timer: typing.Optional[int] = None
    wait_timer_started_at: typing.Optional[dt.datetime] = None
    current_user_can_approve: typing.Optional[bool] = None
    reviewers: typing.Optional[typing.List[PendingDeploymentReviewersItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
