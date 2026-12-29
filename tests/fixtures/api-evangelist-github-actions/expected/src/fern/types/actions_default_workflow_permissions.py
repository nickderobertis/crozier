

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .actions_default_workflow_permissions_default_workflow_permissions import (
    ActionsDefaultWorkflowPermissionsDefaultWorkflowPermissions,
)


class ActionsDefaultWorkflowPermissions(UniversalBaseModel):
    default_workflow_permissions: typing.Optional[ActionsDefaultWorkflowPermissionsDefaultWorkflowPermissions] = None
    can_approve_pull_request_reviews: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
