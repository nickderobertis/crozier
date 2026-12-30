

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_contentwarehouse_v1request_metadata import GoogleCloudContentwarehouseV1RequestMetadata


class GoogleCloudContentwarehouseV1DeleteDocumentLinkRequest(UniversalBaseModel):
    """
    Request message for DocumentLinkService.DeleteDocumentLink.
    """

    request_metadata: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata],
        FieldMetadata(alias="requestMetadata"),
        pydantic.Field(
            alias="requestMetadata",
            description="The meta information collected about the document creator, used to enforce access control for the service.",
        ),
    ] = None
    """
    The meta information collected about the document creator, used to enforce access control for the service.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
