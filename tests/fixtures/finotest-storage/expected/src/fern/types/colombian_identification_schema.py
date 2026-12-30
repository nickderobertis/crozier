

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .colombian_identification_schema_document_type import ColombianIdentificationSchemaDocumentType


class ColombianIdentificationSchema(UniversalBaseModel):
    document_type: typing_extensions.Annotated[
        ColombianIdentificationSchemaDocumentType,
        FieldMetadata(alias="documentType"),
        pydantic.Field(alias="documentType"),
    ]
    legal_identifier: typing_extensions.Annotated[
        str, FieldMetadata(alias="legalIdentifier"), pydantic.Field(alias="legalIdentifier")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
