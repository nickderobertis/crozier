

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ResultsReportApiV1ResultsRunIdReportGetRequestFormat(enum.StrEnum):
    HTML = "html"
    MD = "md"

    def visit(self, html: typing.Callable[[], T_Result], md: typing.Callable[[], T_Result]) -> T_Result:
        if self is ResultsReportApiV1ResultsRunIdReportGetRequestFormat.HTML:
            return html()
        if self is ResultsReportApiV1ResultsRunIdReportGetRequestFormat.MD:
            return md()
