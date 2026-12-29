

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class WorkspaceTaskRetentionPolicy(UniversalBaseModel):
    workspace_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="workspaceId"), pydantic.Field(alias="workspaceId")
    ] = None
    delete_after: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="deleteAfter"),
        pydantic.Field(
            alias="deleteAfter",
            description="The time in hours before an archived task is deleted. A value of `0` disables auto-deletion, keeping the task archived indefinitely.",
        ),
    ]
    """
    The time in hours before an archived task is deleted. A value of `0` disables auto-deletion, keeping the task archived indefinitely.
    """

    archive_after: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="archiveAfter"),
        pydantic.Field(
            alias="archiveAfter",
            description="The time in hours of inactivity after which an active task is automatically archived. Setting this to `0` turns off auto-archiving, leaving the task active indefinitely.",
        ),
    ]
    """
    The time in hours of inactivity after which an active task is automatically archived. Setting this to `0` turns off auto-archiving, leaving the task active indefinitely.
    """

    created_at: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="createdAt"),
        pydantic.Field(alias="createdAt", description="When this TaskRetentionPolicy was applied to this workspace."),
    ] = None
    """
    When this TaskRetentionPolicy was applied to this workspace.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
