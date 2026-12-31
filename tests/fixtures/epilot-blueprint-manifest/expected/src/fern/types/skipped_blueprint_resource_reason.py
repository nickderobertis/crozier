

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SkippedBlueprintResourceReason(enum.StrEnum):
    NOT_FOUND = "not_found"
    SOURCE_VALIDATION_FAILED = "source_validation_failed"
    ENRICHMENT_FAILED = "enrichment_failed"

    def visit(
        self,
        not_found: typing.Callable[[], T_Result],
        source_validation_failed: typing.Callable[[], T_Result],
        enrichment_failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SkippedBlueprintResourceReason.NOT_FOUND:
            return not_found()
        if self is SkippedBlueprintResourceReason.SOURCE_VALIDATION_FAILED:
            return source_validation_failed()
        if self is SkippedBlueprintResourceReason.ENRICHMENT_FAILED:
            return enrichment_failed()
