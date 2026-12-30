

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_contentwarehouse_v1document_link_state import GoogleCloudContentwarehouseV1DocumentLinkState
from .google_cloud_contentwarehouse_v1document_reference import GoogleCloudContentwarehouseV1DocumentReference


class GoogleCloudContentwarehouseV1DocumentLink(UniversalBaseModel):
    """
    A document-link between source and target document.
    """

    create_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="createTime"),
        pydantic.Field(alias="createTime", description="Output only. The time when the documentLink is created."),
    ] = None
    """
    Output only. The time when the documentLink is created.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Description of this document-link.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of this document-link. It is required that the parent derived form the name to be consistent with the source document reference. Otherwise an exception will be thrown. Format: projects/{project_number}/locations/{location}/documents/{source_document_id}/documentLinks/{document_link_id}.
    """

    source_document_reference: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1DocumentReference],
        FieldMetadata(alias="sourceDocumentReference"),
        pydantic.Field(alias="sourceDocumentReference", description="Document references of the source document."),
    ] = None
    """
    Document references of the source document.
    """

    state: typing.Optional[GoogleCloudContentwarehouseV1DocumentLinkState] = pydantic.Field(default=None)
    """
    The state of the documentlink. If target node has been deleted, the link is marked as invalid. Removing a source node will result in removal of all associated links.
    """

    target_document_reference: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1DocumentReference],
        FieldMetadata(alias="targetDocumentReference"),
        pydantic.Field(alias="targetDocumentReference", description="Document references of the target document."),
    ] = None
    """
    Document references of the target document.
    """

    update_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="updateTime"),
        pydantic.Field(alias="updateTime", description="Output only. The time when the documentLink is last updated."),
    ] = None
    """
    Output only. The time when the documentLink is last updated.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
