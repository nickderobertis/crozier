

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IndexingConverterRichContentDataRangeTextCompressionMethod(enum.StrEnum):
    """
    Method used to compress the 'text' field. May be present only when the 'text' is present.
    """

    TEXT_COMPRESSION_NONE = "TEXT_COMPRESSION_NONE"
    TEXT_COMPRESSION_BMDIFF = "TEXT_COMPRESSION_BMDIFF"

    def visit(
        self,
        text_compression_none: typing.Callable[[], T_Result],
        text_compression_bmdiff: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IndexingConverterRichContentDataRangeTextCompressionMethod.TEXT_COMPRESSION_NONE:
            return text_compression_none()
        if self is IndexingConverterRichContentDataRangeTextCompressionMethod.TEXT_COMPRESSION_BMDIFF:
            return text_compression_bmdiff()
