

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ResponseIncompleteDetailsReason(enum.StrEnum):
    MAX_OUTPUT_TOKENS = "max_output_tokens"
    CONTENT_FILTER = "content_filter"

    def visit(
        self, max_output_tokens: typing.Callable[[], T_Result], content_filter: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is ResponseIncompleteDetailsReason.MAX_OUTPUT_TOKENS:
            return max_output_tokens()
        if self is ResponseIncompleteDetailsReason.CONTENT_FILTER:
            return content_filter()
