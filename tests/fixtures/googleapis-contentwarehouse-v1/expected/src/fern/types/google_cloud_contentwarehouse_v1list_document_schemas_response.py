

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .google_cloud_contentwarehouse_v1document_schema import GoogleCloudContentwarehouseV1DocumentSchema


class GoogleCloudContentwarehouseV1ListDocumentSchemasResponse(UniversalBaseModel):
    """
    Response message for DocumentSchemaService.ListDocumentSchemas.
    """

    document_schemas: typing_extensions.Annotated[
        typing.Optional[typing.List[GoogleCloudContentwarehouseV1DocumentSchema]],
        FieldMetadata(alias="documentSchemas"),
        pydantic.Field(alias="documentSchemas", description="The document schemas from the specified parent."),
    ] = None
    """
    The document schemas from the specified parent.
    """

    next_page_token: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="nextPageToken"),
        pydantic.Field(
            alias="nextPageToken",
            description="A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages.",
        ),
    ] = None
    """
    A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(GoogleCloudContentwarehouseV1ListDocumentSchemasResponse)
