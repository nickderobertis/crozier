

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .document_source_type import DocumentSourceType
from .document_type import DocumentType


class Document(UniversalBaseModel):
    document_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="documentId"), pydantic.Field(alias="documentId")
    ] = None
    name: str
    type: DocumentType
    summary: typing.Optional[str] = None
    source_type: typing_extensions.Annotated[
        DocumentSourceType, FieldMetadata(alias="sourceType"), pydantic.Field(alias="sourceType")
    ]
    source_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="sourceUrl"), pydantic.Field(alias="sourceUrl")
    ] = None
    other_type_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="otherTypeName"), pydantic.Field(alias="otherTypeName")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
