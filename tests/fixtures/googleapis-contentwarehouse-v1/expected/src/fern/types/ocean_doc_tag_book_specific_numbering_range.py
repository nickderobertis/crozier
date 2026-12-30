

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class OceanDocTagBookSpecificNumberingRange(UniversalBaseModel):
    """
    These are copies of MetadataNumberingRange's from ocean/metadata/metadata_range.proto. They should be used for rendering volume numbering information in search results (as this protobuf is the only piece of data available at that point). The numbering can look like "Volume 1" or "Parts A-D" Schema is volume/part/etc, type arabic number/roman number/letter/etc (these are both enums from ocean/metadata/metadata_enums.proto). In most cases there is only one numbering range (e.g. "Volume 1, Issue 2"), but in general the ranges may be disjoint (e.g. "Volumes 2, 3 and 7")
    """

    end_numbering: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="endNumbering"), pydantic.Field(alias="endNumbering")
    ] = None
    number_type: typing_extensions.Annotated[
        typing.Optional[typing.List[int]], FieldMetadata(alias="numberType"), pydantic.Field(alias="numberType")
    ] = None
    numbering_schema: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="numberingSchema"),
        pydantic.Field(alias="numberingSchema"),
    ] = None
    start_numbering: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="startNumbering"), pydantic.Field(alias="startNumbering")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
