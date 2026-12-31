

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class SchemaSnapshotRequestExport(enum.StrEnum):
    CSV = "csv"
    CSV_UTF8 = "csv_utf8"
    JSON = "json"
    XML = "xml"
    YAML = "yaml"

    def visit(
        self,
        csv: typing.Callable[[], T_Result],
        csv_utf8: typing.Callable[[], T_Result],
        json: typing.Callable[[], T_Result],
        xml: typing.Callable[[], T_Result],
        yaml: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SchemaSnapshotRequestExport.CSV:
            return csv()
        if self is SchemaSnapshotRequestExport.CSV_UTF8:
            return csv_utf8()
        if self is SchemaSnapshotRequestExport.JSON:
            return json()
        if self is SchemaSnapshotRequestExport.XML:
            return xml()
        if self is SchemaSnapshotRequestExport.YAML:
            return yaml()
