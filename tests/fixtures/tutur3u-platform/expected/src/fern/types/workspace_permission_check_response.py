

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class WorkspacePermissionCheckResponse(UniversalBaseModel):
    has_permission: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="hasPermission"),
        pydantic.Field(
            alias="hasPermission",
            description="Whether the authenticated workspace caller has the requested permission. Workspace creators and callers with admin permission follow the legacy all-permission shortcut.",
        ),
    ]
    """
    Whether the authenticated workspace caller has the requested permission. Workspace creators and callers with admin permission follow the legacy all-permission shortcut.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
