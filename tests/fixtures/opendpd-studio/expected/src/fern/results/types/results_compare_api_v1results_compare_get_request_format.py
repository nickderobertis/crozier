

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ResultsCompareApiV1ResultsCompareGetRequestFormat(enum.StrEnum):
    JSON = "json"
    CSV = "csv"

    def visit(self, json: typing.Callable[[], T_Result], csv: typing.Callable[[], T_Result]) -> T_Result:
        if self is ResultsCompareApiV1ResultsCompareGetRequestFormat.JSON:
            return json()
        if self is ResultsCompareApiV1ResultsCompareGetRequestFormat.CSV:
            return csv()
