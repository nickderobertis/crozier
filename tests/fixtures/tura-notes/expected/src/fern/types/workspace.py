

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .workspace_permissions_item import WorkspacePermissionsItem


class Workspace(UniversalBaseModel):
    name: str
    scope: str
    permissions: typing.List[WorkspacePermissionsItem]
    review: bool

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
