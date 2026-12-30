

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_rpc_status import GoogleRpcStatus


class GoogleCloudContentwarehouseV1RunPipelineMetadataIndividualDocumentStatus(UniversalBaseModel):
    """
    The status of processing a document.
    """

    document_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="documentId"),
        pydantic.Field(alias="documentId", description="Document identifier of an existing document."),
    ] = None
    """
    Document identifier of an existing document.
    """

    status: typing.Optional[GoogleRpcStatus] = pydantic.Field(default=None)
    """
    The status processing the document.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
