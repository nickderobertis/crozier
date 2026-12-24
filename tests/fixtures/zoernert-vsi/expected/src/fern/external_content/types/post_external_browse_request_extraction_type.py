

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostExternalBrowseRequestExtractionType(enum.StrEnum):
    """
    Type of content extraction to perform
    """

    SUMMARY = "summary"
    FULL = "full"
    STRUCTURED = "structured"
    FACTS = "facts"

    def visit(
        self,
        summary: typing.Callable[[], T_Result],
        full: typing.Callable[[], T_Result],
        structured: typing.Callable[[], T_Result],
        facts: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PostExternalBrowseRequestExtractionType.SUMMARY:
            return summary()
        if self is PostExternalBrowseRequestExtractionType.FULL:
            return full()
        if self is PostExternalBrowseRequestExtractionType.STRUCTURED:
            return structured()
        if self is PostExternalBrowseRequestExtractionType.FACTS:
            return facts()
