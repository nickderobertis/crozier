

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PublicationDataSourceFormat(enum.StrEnum):
    JSON = "json"
    CSV = "csv"
    SQLITE = "sqlite"

    def visit(
        self,
        json: typing.Callable[[], T_Result],
        csv: typing.Callable[[], T_Result],
        sqlite: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PublicationDataSourceFormat.JSON:
            return json()
        if self is PublicationDataSourceFormat.CSV:
            return csv()
        if self is PublicationDataSourceFormat.SQLITE:
            return sqlite()
