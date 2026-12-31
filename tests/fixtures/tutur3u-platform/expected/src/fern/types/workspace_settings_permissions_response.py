

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class WorkspaceSettingsPermissionsResponse(UniversalBaseModel):
    manage_subscription: bool = pydantic.Field()
    """
    Whether the caller can manage the workspace subscription.
    """

    manage_workspace_settings: bool = pydantic.Field()
    """
    Whether the caller can manage workspace settings.
    """

    manage_workspace_members: bool = pydantic.Field()
    """
    Whether the caller can manage workspace members.
    """

    manage_workspace_roles: bool = pydantic.Field()
    """
    Whether the caller can manage workspace roles.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
