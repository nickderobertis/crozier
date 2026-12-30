

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoogleCloudContentwarehouseV1DocumentReference(UniversalBaseModel):
    """
    References to the documents.
    """

    create_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="createTime"),
        pydantic.Field(alias="createTime", description="Output only. The time when the document is created."),
    ] = None
    """
    Output only. The time when the document is created.
    """

    delete_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="deleteTime"),
        pydantic.Field(alias="deleteTime", description="Output only. The time when the document is deleted."),
    ] = None
    """
    Output only. The time when the document is deleted.
    """

    display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayName"),
        pydantic.Field(
            alias="displayName",
            description="display_name of the referenced document; this name does not need to be consistent to the display_name in the Document proto, depending on the ACL constraint.",
        ),
    ] = None
    """
    display_name of the referenced document; this name does not need to be consistent to the display_name in the Document proto, depending on the ACL constraint.
    """

    document_is_folder: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="documentIsFolder"),
        pydantic.Field(alias="documentIsFolder", description="The document type of the document being referenced."),
    ] = None
    """
    The document type of the document being referenced.
    """

    document_is_legal_hold_folder: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="documentIsLegalHoldFolder"),
        pydantic.Field(alias="documentIsLegalHoldFolder", description="Document is a folder with legal hold."),
    ] = None
    """
    Document is a folder with legal hold.
    """

    document_is_retention_folder: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="documentIsRetentionFolder"),
        pydantic.Field(alias="documentIsRetentionFolder", description="Document is a folder with retention policy."),
    ] = None
    """
    Document is a folder with retention policy.
    """

    document_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="documentName"),
        pydantic.Field(alias="documentName", description="Required. Name of the referenced document."),
    ] = None
    """
    Required. Name of the referenced document.
    """

    snippet: typing.Optional[str] = pydantic.Field(default=None)
    """
    Stores the subset of the referenced document's content. This is useful to allow user peek the information of the referenced document.
    """

    update_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="updateTime"),
        pydantic.Field(alias="updateTime", description="Output only. The time when the document is last updated."),
    ] = None
    """
    Output only. The time when the document is last updated.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
