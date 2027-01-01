

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .did_document import DidDocument
from .did_document_metadata import DidDocumentMetadata
from .did_resolution_metadata import DidResolutionMetadata


class DidResolutionResult(UniversalBaseModel):
    context: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="@context"),
        pydantic.Field(alias="@context", description="The JSON-LD context for the DID resolution result."),
    ]
    """
    The JSON-LD context for the DID resolution result.
    """

    did_document: typing_extensions.Annotated[
        typing.Optional[DidDocument], FieldMetadata(alias="didDocument"), pydantic.Field(alias="didDocument")
    ] = None
    did_document_metadata: typing_extensions.Annotated[
        DidDocumentMetadata, FieldMetadata(alias="didDocumentMetadata"), pydantic.Field(alias="didDocumentMetadata")
    ]
    did_resolution_metadata: typing_extensions.Annotated[
        DidResolutionMetadata,
        FieldMetadata(alias="didResolutionMetadata"),
        pydantic.Field(alias="didResolutionMetadata"),
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
