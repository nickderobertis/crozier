

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .document_type import DocumentType
from .document_visibility import DocumentVisibility


class Document(UniversalBaseModel):
    id: str
    user_id: typing_extensions.Annotated[str, FieldMetadata(alias="userId"), pydantic.Field(alias="userId")]
    type: DocumentType
    title: str
    slug: str = pydantic.Field()
    """
    Unique per user. Also used as the portfolio subdomain slug for PORTFOLIO documents.
    """

    tags: typing.List[str]
    content: typing.Dict[str, typing.Any] = pydantic.Field()
    """
    Document-type-specific JSON payload (resume schema, portfolio schema, etc).
    """

    metadata: typing.Optional[typing.Dict[str, typing.Any]] = None
    template_id: typing_extensions.Annotated[str, FieldMetadata(alias="templateId"), pydantic.Field(alias="templateId")]
    schema_version: typing_extensions.Annotated[
        int, FieldMetadata(alias="schemaVersion"), pydantic.Field(alias="schemaVersion")
    ]
    revision: int = pydantic.Field()
    """
    Incremented on every update. Required (and checked) on PATCH for optimistic concurrency control.
    """

    visibility: DocumentVisibility
    last_synced_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="lastSyncedAt"), pydantic.Field(alias="lastSyncedAt")
    ] = None
    created_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ]
    updated_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")
    ]
    deleted_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="deletedAt"),
        pydantic.Field(
            alias="deletedAt",
            description="Set by soft delete. Documents with a non-null deletedAt are excluded from list/get.",
        ),
    ] = None
    """
    Set by soft delete. Documents with a non-null deletedAt are excluded from list/get.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
