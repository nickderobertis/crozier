

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .enterprise_topaz_sidekick_common_document_drive_document_metadata_scope import (
    EnterpriseTopazSidekickCommonDocumentDriveDocumentMetadataScope,
)


class EnterpriseTopazSidekickCommonDocumentDriveDocumentMetadata(UniversalBaseModel):
    """
    Meta data for drive documents.
    """

    document_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="documentId"),
        pydantic.Field(
            alias="documentId",
            description="The drive document cosmo id. Client could use the id to build a URL to open a document. Please use Document.document_id.",
        ),
    ] = None
    """
    The drive document cosmo id. Client could use the id to build a URL to open a document. Please use Document.document_id.
    """

    is_private: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isPrivate"),
        pydantic.Field(
            alias="isPrivate",
            description="Additional field to identify whether a document is private since scope set to LIMITED can mean both that the doc is private or that it's shared with others. is_private indicates whether the doc is not shared with anyone except for the owner.",
        ),
    ] = None
    """
    Additional field to identify whether a document is private since scope set to LIMITED can mean both that the doc is private or that it's shared with others. is_private indicates whether the doc is not shared with anyone except for the owner.
    """

    last_comment_time_ms: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastCommentTimeMs"),
        pydantic.Field(
            alias="lastCommentTimeMs",
            description="Timestamp of the most recent comment added to the document in milliseconds since epoch.",
        ),
    ] = None
    """
    Timestamp of the most recent comment added to the document in milliseconds since epoch.
    """

    last_edit_time_ms: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastEditTimeMs"),
        pydantic.Field(
            alias="lastEditTimeMs",
            description="Timestamp of the most recent edit from the current user in milliseconds since epoch.",
        ),
    ] = None
    """
    Timestamp of the most recent edit from the current user in milliseconds since epoch.
    """

    last_modification_time_millis: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastModificationTimeMillis"),
        pydantic.Field(
            alias="lastModificationTimeMillis",
            description="Last modification time of the document (independent of the user that modified it).",
        ),
    ] = None
    """
    Last modification time of the document (independent of the user that modified it).
    """

    last_updated_time_ms: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastUpdatedTimeMs"),
        pydantic.Field(
            alias="lastUpdatedTimeMs",
            description="Timestamp of the last updated time of the document in milliseconds since epoch.",
        ),
    ] = None
    """
    Timestamp of the last updated time of the document in milliseconds since epoch.
    """

    last_view_time_ms: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastViewTimeMs"),
        pydantic.Field(
            alias="lastViewTimeMs",
            description="Timestamp of the most recent view from the current user in milliseconds since epoch.",
        ),
    ] = None
    """
    Timestamp of the most recent view from the current user in milliseconds since epoch.
    """

    owner: typing.Optional["EnterpriseTopazSidekickCommonPerson"] = pydantic.Field(default=None)
    """
    The owner of the document.
    """

    scope: typing.Optional[EnterpriseTopazSidekickCommonDocumentDriveDocumentMetadataScope] = pydantic.Field(
        default=None
    )
    """
    ACL scope of the document which identifies the sharing status of the doc (e.g., limited, shared with link, team drive, ...).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .enterprise_topaz_sidekick_common_person import EnterpriseTopazSidekickCommonPerson

update_forward_refs(
    EnterpriseTopazSidekickCommonDocumentDriveDocumentMetadata,
    EnterpriseTopazSidekickCommonPerson=EnterpriseTopazSidekickCommonPerson,
)
