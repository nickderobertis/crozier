

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BatchJobType(enum.StrEnum):
    """
    Type of batch processing operation.
    """

    PARSE = "parse"
    EXTRACT = "extract"
    CLASSIFY = "classify"

    def visit(
        self,
        parse: typing.Callable[[], T_Result],
        extract: typing.Callable[[], T_Result],
        classify: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BatchJobType.PARSE:
            return parse()
        if self is BatchJobType.EXTRACT:
            return extract()
        if self is BatchJobType.CLASSIFY:
            return classify()
