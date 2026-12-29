

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .actions_repository_permissions_allowed_actions import ActionsRepositoryPermissionsAllowedActions


class ActionsRepositoryPermissions(UniversalBaseModel):
    enabled: typing.Optional[bool] = None
    allowed_actions: typing.Optional[ActionsRepositoryPermissionsAllowedActions] = None
    selected_actions_url: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
