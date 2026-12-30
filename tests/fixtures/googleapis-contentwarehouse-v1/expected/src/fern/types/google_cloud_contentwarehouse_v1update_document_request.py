

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .google_cloud_contentwarehouse_v1cloud_ai_document_option import GoogleCloudContentwarehouseV1CloudAiDocumentOption
from .google_cloud_contentwarehouse_v1document import GoogleCloudContentwarehouseV1Document
from .google_cloud_contentwarehouse_v1request_metadata import GoogleCloudContentwarehouseV1RequestMetadata
from .google_cloud_contentwarehouse_v1update_options import GoogleCloudContentwarehouseV1UpdateOptions


class GoogleCloudContentwarehouseV1UpdateDocumentRequest(UniversalBaseModel):
    """
    Request message for DocumentService.UpdateDocument.
    """

    cloud_ai_document_option: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1CloudAiDocumentOption],
        FieldMetadata(alias="cloudAiDocumentOption"),
        pydantic.Field(
            alias="cloudAiDocumentOption",
            description="Request Option for processing Cloud AI Document in Document Warehouse. This field offers limited support for mapping entities from Cloud AI Document to Warehouse Document. Please consult with product team before using this field and other available options.",
        ),
    ] = None
    """
    Request Option for processing Cloud AI Document in Document Warehouse. This field offers limited support for mapping entities from Cloud AI Document to Warehouse Document. Please consult with product team before using this field and other available options.
    """

    document: typing.Optional[GoogleCloudContentwarehouseV1Document] = pydantic.Field(default=None)
    """
    Required. The document to update.
    """

    request_metadata: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata],
        FieldMetadata(alias="requestMetadata"),
        pydantic.Field(
            alias="requestMetadata",
            description="The meta information collected about the end user, used to enforce access control for the service.",
        ),
    ] = None
    """
    The meta information collected about the end user, used to enforce access control for the service.
    """

    update_options: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1UpdateOptions],
        FieldMetadata(alias="updateOptions"),
        pydantic.Field(alias="updateOptions", description="Options for the update operation."),
    ] = None
    """
    Options for the update operation.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(GoogleCloudContentwarehouseV1UpdateDocumentRequest)
