

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .doc_properties import DocProperties
from .g_document_base import GDocumentBase
from .per_doc_data import PerDocData


class CompositeDocIncludedContent(UniversalBaseModel):
    source_type_bitfield: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="SourceTypeBitfield"),
        pydantic.Field(
            alias="SourceTypeBitfield",
            description="Indicate how this content came to be included. Legal values are constructed by bitwise-OR-ing values from the included_content::SourceType enum. Default SourceTypeBitfield = included_content::INCLUDED_FRAME",
        ),
    ] = None
    """
    Indicate how this content came to be included. Legal values are constructed by bitwise-OR-ing values from the included_content::SourceType enum. Default SourceTypeBitfield = included_content::INCLUDED_FRAME
    """

    included_doc: typing_extensions.Annotated[
        typing.Optional[GDocumentBase], FieldMetadata(alias="includedDoc"), pydantic.Field(alias="includedDoc")
    ] = None
    link_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="linkUrl"), pydantic.Field(alias="linkUrl")
    ] = None
    per_doc_data: typing_extensions.Annotated[
        typing.Optional[PerDocData], FieldMetadata(alias="perDocData"), pydantic.Field(alias="perDocData")
    ] = None
    properties: typing.Optional[DocProperties] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
