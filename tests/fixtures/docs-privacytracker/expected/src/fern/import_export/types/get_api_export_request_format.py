

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiExportRequestFormat(enum.StrEnum):
    CSV = "csv"
    JSON = "json"

    def visit(self, csv: typing.Callable[[], T_Result], json: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetApiExportRequestFormat.CSV:
            return csv()
        if self is GetApiExportRequestFormat.JSON:
            return json()
