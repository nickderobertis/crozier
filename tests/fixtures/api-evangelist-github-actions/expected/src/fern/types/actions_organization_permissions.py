

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .actions_organization_permissions_allowed_actions import ActionsOrganizationPermissionsAllowedActions
from .actions_organization_permissions_enabled_repositories import ActionsOrganizationPermissionsEnabledRepositories


class ActionsOrganizationPermissions(UniversalBaseModel):
    enabled_repositories: typing.Optional[ActionsOrganizationPermissionsEnabledRepositories] = None
    selected_repositories_url: typing.Optional[str] = None
    allowed_actions: typing.Optional[ActionsOrganizationPermissionsAllowedActions] = None
    selected_actions_url: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
