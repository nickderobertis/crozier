

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ReportType(enum.StrEnum):
    COLUMN_TYPE_MISMATCH = "COLUMN_TYPE_MISMATCH"
    GROUPED_HEADER = "GROUPED_HEADER"
    EMPTY_HEADER = "EMPTY_HEADER"
    EMPTY_ROW = "EMPTY_ROW"
    EMPTY_COLUMN = "EMPTY_COLUMN"
    SAME_AS_HEADER = "SAME_AS_HEADER"
    MISSING_ENTRY = "MISSING_ENTRY"
    MERGEABLE_COLUMNS = "MERGEABLE_COLUMNS"
    SPLIT_ROW = "SPLIT_ROW"
    SUM = "SUM"
    TRANSPOSE_MATRIX = "TRANSPOSE_MATRIX"

    def visit(
        self,
        column_type_mismatch: typing.Callable[[], T_Result],
        grouped_header: typing.Callable[[], T_Result],
        empty_header: typing.Callable[[], T_Result],
        empty_row: typing.Callable[[], T_Result],
        empty_column: typing.Callable[[], T_Result],
        same_as_header: typing.Callable[[], T_Result],
        missing_entry: typing.Callable[[], T_Result],
        mergeable_columns: typing.Callable[[], T_Result],
        split_row: typing.Callable[[], T_Result],
        sum: typing.Callable[[], T_Result],
        transpose_matrix: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ReportType.COLUMN_TYPE_MISMATCH:
            return column_type_mismatch()
        if self is ReportType.GROUPED_HEADER:
            return grouped_header()
        if self is ReportType.EMPTY_HEADER:
            return empty_header()
        if self is ReportType.EMPTY_ROW:
            return empty_row()
        if self is ReportType.EMPTY_COLUMN:
            return empty_column()
        if self is ReportType.SAME_AS_HEADER:
            return same_as_header()
        if self is ReportType.MISSING_ENTRY:
            return missing_entry()
        if self is ReportType.MERGEABLE_COLUMNS:
            return mergeable_columns()
        if self is ReportType.SPLIT_ROW:
            return split_row()
        if self is ReportType.SUM:
            return sum()
        if self is ReportType.TRANSPOSE_MATRIX:
            return transpose_matrix()
