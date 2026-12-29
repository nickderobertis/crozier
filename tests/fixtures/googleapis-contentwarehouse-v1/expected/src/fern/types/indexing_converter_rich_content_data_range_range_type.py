

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IndexingConverterRichContentDataRangeRangeType(enum.StrEnum):
    ORIGINAL_AND_PROCESSED = "ORIGINAL_AND_PROCESSED"
    ORIGINAL_ONLY = "ORIGINAL_ONLY"
    PROCESSED_ONLY = "PROCESSED_ONLY"
    ORIGINAL_AND_INTERMEDIATE = "ORIGINAL_AND_INTERMEDIATE"
    INTERMEDIATE_ONLY = "INTERMEDIATE_ONLY"

    def visit(
        self,
        original_and_processed: typing.Callable[[], T_Result],
        original_only: typing.Callable[[], T_Result],
        processed_only: typing.Callable[[], T_Result],
        original_and_intermediate: typing.Callable[[], T_Result],
        intermediate_only: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IndexingConverterRichContentDataRangeRangeType.ORIGINAL_AND_PROCESSED:
            return original_and_processed()
        if self is IndexingConverterRichContentDataRangeRangeType.ORIGINAL_ONLY:
            return original_only()
        if self is IndexingConverterRichContentDataRangeRangeType.PROCESSED_ONLY:
            return processed_only()
        if self is IndexingConverterRichContentDataRangeRangeType.ORIGINAL_AND_INTERMEDIATE:
            return original_and_intermediate()
        if self is IndexingConverterRichContentDataRangeRangeType.INTERMEDIATE_ONLY:
            return intermediate_only()
