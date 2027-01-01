

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class WorkspacePostPermissionsResponse(UniversalBaseModel):
    can_approve_posts: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="canApprovePosts"),
        pydantic.Field(
            alias="canApprovePosts",
            description="Whether the authenticated caller has the workspace approve_posts permission. False is also returned for unauthenticated or unresolved callers.",
        ),
    ]
    """
    Whether the authenticated caller has the workspace approve_posts permission. False is also returned for unauthenticated or unresolved callers.
    """

    can_force_send_posts: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="canForceSendPosts"),
        pydantic.Field(
            alias="canForceSendPosts",
            description="Whether the authenticated caller has the root workspace manage_workspace_roles permission. False is also returned for unauthenticated or unresolved callers.",
        ),
    ]
    """
    Whether the authenticated caller has the root workspace manage_workspace_roles permission. False is also returned for unauthenticated or unresolved callers.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
