

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ExportRequestFormat(enum.StrEnum):
    """
    What file format to save the export to. One of csv, csv_utf8, xml, json, yaml
    """

    CSV = "csv"
    CSV_UTF8 = "csv_utf8"
    XML = "xml"
    JSON = "json"
    YAML = "yaml"

    def visit(
        self,
        csv: typing.Callable[[], T_Result],
        csv_utf8: typing.Callable[[], T_Result],
        xml: typing.Callable[[], T_Result],
        json: typing.Callable[[], T_Result],
        yaml: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ExportRequestFormat.CSV:
            return csv()
        if self is ExportRequestFormat.CSV_UTF8:
            return csv_utf8()
        if self is ExportRequestFormat.XML:
            return xml()
        if self is ExportRequestFormat.JSON:
            return json()
        if self is ExportRequestFormat.YAML:
            return yaml()
