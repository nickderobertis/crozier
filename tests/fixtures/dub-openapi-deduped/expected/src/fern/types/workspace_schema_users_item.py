

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .workspace_schema_users_item_role import WorkspaceSchemaUsersItemRole


class WorkspaceSchemaUsersItem(UniversalBaseModel):
    role: WorkspaceSchemaUsersItemRole = pydantic.Field()
    """
    The role of the authenticated user in the workspace.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
