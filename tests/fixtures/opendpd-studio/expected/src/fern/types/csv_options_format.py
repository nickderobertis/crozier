

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CsvOptionsFormat(enum.StrEnum):
    AUTO = "auto"
    COMPLEX_PAIR = "complex_pair"
    IQ_COLUMNS = "iq_columns"

    def visit(
        self,
        auto: typing.Callable[[], T_Result],
        complex_pair: typing.Callable[[], T_Result],
        iq_columns: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CsvOptionsFormat.AUTO:
            return auto()
        if self is CsvOptionsFormat.COMPLEX_PAIR:
            return complex_pair()
        if self is CsvOptionsFormat.IQ_COLUMNS:
            return iq_columns()
