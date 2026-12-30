

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IndexingConverterRichContentDataRangeSourceType(enum.StrEnum):
    """
    The source of this range of content. Present iff 'type' is PROCESSED_ONLY or INTERMEDIATE_ONLY. Note: 'source_type' is not present for ORIGINAL_AND_PROCESSED, ORIGINAL_ONLY, and ORIGINAL_AND_INTERMEDIATE because for those range types the source of their content is the original crawled content.
    """

    SEPARATOR = "SEPARATOR"
    FRAME = "FRAME"
    DOMTRACKER_JAVASCRIPT = "DOMTRACKER_JAVASCRIPT"
    FLASH = "FLASH"
    IFRAME = "IFRAME"
    WEBKIT_PHRASES_DEPRECATED = "WEBKIT_PHRASES_DEPRECATED"
    WEBKIT_CONTENT_REPLACEMENT = "WEBKIT_CONTENT_REPLACEMENT"

    def visit(
        self,
        separator: typing.Callable[[], T_Result],
        frame: typing.Callable[[], T_Result],
        domtracker_javascript: typing.Callable[[], T_Result],
        flash: typing.Callable[[], T_Result],
        iframe: typing.Callable[[], T_Result],
        webkit_phrases_deprecated: typing.Callable[[], T_Result],
        webkit_content_replacement: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IndexingConverterRichContentDataRangeSourceType.SEPARATOR:
            return separator()
        if self is IndexingConverterRichContentDataRangeSourceType.FRAME:
            return frame()
        if self is IndexingConverterRichContentDataRangeSourceType.DOMTRACKER_JAVASCRIPT:
            return domtracker_javascript()
        if self is IndexingConverterRichContentDataRangeSourceType.FLASH:
            return flash()
        if self is IndexingConverterRichContentDataRangeSourceType.IFRAME:
            return iframe()
        if self is IndexingConverterRichContentDataRangeSourceType.WEBKIT_PHRASES_DEPRECATED:
            return webkit_phrases_deprecated()
        if self is IndexingConverterRichContentDataRangeSourceType.WEBKIT_CONTENT_REPLACEMENT:
            return webkit_content_replacement()
