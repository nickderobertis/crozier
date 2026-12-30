

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .indexing_converter_rich_content_data_range_range_type import IndexingConverterRichContentDataRangeRangeType
from .indexing_converter_rich_content_data_range_source_type import IndexingConverterRichContentDataRangeSourceType
from .indexing_converter_rich_content_data_range_text_compression_method import (
    IndexingConverterRichContentDataRangeTextCompressionMethod,
)


class IndexingConverterRichContentDataRange(UniversalBaseModel):
    """
    Stores an ordered list of ranges of content from the original, processed, and intermediate content, such that: 1. The original content can be reconstructed from the ranges of type ORIGINAL_AND_PROCESSED, ORIGINAL_ONLY, and ORIGINAL_AND_INTERMEDIATE. 2. The processed content can be reconstructed from the ranges of type ORIGINAL_AND_PROCESSED and PROCESSED_ONLY. 3. The intermediate content (if present) can be reconstructed from the ranges of type ORIGINAL_AND_INTERMEDIATE and INTERMEDIATE_ONLY.
    """

    range_type: typing_extensions.Annotated[
        typing.Optional[IndexingConverterRichContentDataRangeRangeType],
        FieldMetadata(alias="rangeType"),
        pydantic.Field(alias="rangeType"),
    ] = None
    size: typing.Optional[int] = pydantic.Field(default=None)
    """
    Range size when uncompressed, in bytes.
    """

    source_type: typing_extensions.Annotated[
        typing.Optional[IndexingConverterRichContentDataRangeSourceType],
        FieldMetadata(alias="sourceType"),
        pydantic.Field(
            alias="sourceType",
            description="The source of this range of content. Present iff 'type' is PROCESSED_ONLY or INTERMEDIATE_ONLY. Note: 'source_type' is not present for ORIGINAL_AND_PROCESSED, ORIGINAL_ONLY, and ORIGINAL_AND_INTERMEDIATE because for those range types the source of their content is the original crawled content.",
        ),
    ] = None
    """
    The source of this range of content. Present iff 'type' is PROCESSED_ONLY or INTERMEDIATE_ONLY. Note: 'source_type' is not present for ORIGINAL_AND_PROCESSED, ORIGINAL_ONLY, and ORIGINAL_AND_INTERMEDIATE because for those range types the source of their content is the original crawled content.
    """

    source_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sourceUrl"),
        pydantic.Field(
            alias="sourceUrl",
            description="The source URL of this range of content. Present iff 'source_type' is present and 'source_type' is FRAME or FLASH or IFRAME.",
        ),
    ] = None
    """
    The source URL of this range of content. Present iff 'source_type' is present and 'source_type' is FRAME or FLASH or IFRAME.
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    The content of the range, compressed with 'text_compression_method'. Present iff 'type' is ORIGINAL_ONLY or ORIGINAL_AND_INTERMEDIATE or INTERMEDIATE_ONLY. Useful to reconstruct the original content or the intermediate content. Note: 'text' is not present for ORIGINAL_AND_PROCESSED and PROCESSED_ONLY because the processed content is already stored separately (in the contents column, and in CompositeDoc.doc.Content.Representation).
    """

    text_compression_method: typing_extensions.Annotated[
        typing.Optional[IndexingConverterRichContentDataRangeTextCompressionMethod],
        FieldMetadata(alias="textCompressionMethod"),
        pydantic.Field(
            alias="textCompressionMethod",
            description="Method used to compress the 'text' field. May be present only when the 'text' is present.",
        ),
    ] = None
    """
    Method used to compress the 'text' field. May be present only when the 'text' is present.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
