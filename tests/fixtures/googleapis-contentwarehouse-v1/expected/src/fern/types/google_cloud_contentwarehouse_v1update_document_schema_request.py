

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .google_cloud_contentwarehouse_v1document_schema import GoogleCloudContentwarehouseV1DocumentSchema


class GoogleCloudContentwarehouseV1UpdateDocumentSchemaRequest(UniversalBaseModel):
    """
    Request message for DocumentSchemaService.UpdateDocumentSchema.
    """

    document_schema: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1DocumentSchema],
        FieldMetadata(alias="documentSchema"),
        pydantic.Field(alias="documentSchema", description="Required. The document schema to update with."),
    ] = None
    """
    Required. The document schema to update with.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(GoogleCloudContentwarehouseV1UpdateDocumentSchemaRequest)
