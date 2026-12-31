

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ConverterType(enum.StrEnum):
    """
    This enum is used as a discriminator for structures.
    """

    REMOVE_GROUPED_HEADER = "REMOVE_GROUPED_HEADER"
    FILL_EMPTY_ROW = "FILL_EMPTY_ROW"
    FILL_EMPTY_COLUMN = "FILL_EMPTY_COLUMN"
    REMOVE_COLUMN_BY_INDEX = "REMOVE_COLUMN_BY_INDEX"
    REMOVE_ROW_BY_INDEX = "REMOVE_ROW_BY_INDEX"
    ADD_HEADER_NAME = "ADD_HEADER_NAME"
    REMOVE_FOOTER = "REMOVE_FOOTER"
    REMOVE_HEADER = "REMOVE_HEADER"
    REPLACE_ENTRIES = "REPLACE_ENTRIES"
    SPLIT_CELL = "SPLIT_CELL"
    REMOVE_INVALID_ROWS = "REMOVE_INVALID_ROWS"
    REMOVE_TRAILING_COLUMN = "REMOVE_TRAILING_COLUMN"
    REMOVE_LEADING_COLUMN = "REMOVE_LEADING_COLUMN"
    MERGE_COLUMNS = "MERGE_COLUMNS"
    TRANSPOSE_MATRIX = "TRANSPOSE_MATRIX"
    PIVOT_MATRIX = "PIVOT_MATRIX"
    REMOVE_KEYWORD = "REMOVE_KEYWORD"

    def visit(
        self,
        remove_grouped_header: typing.Callable[[], T_Result],
        fill_empty_row: typing.Callable[[], T_Result],
        fill_empty_column: typing.Callable[[], T_Result],
        remove_column_by_index: typing.Callable[[], T_Result],
        remove_row_by_index: typing.Callable[[], T_Result],
        add_header_name: typing.Callable[[], T_Result],
        remove_footer: typing.Callable[[], T_Result],
        remove_header: typing.Callable[[], T_Result],
        replace_entries: typing.Callable[[], T_Result],
        split_cell: typing.Callable[[], T_Result],
        remove_invalid_rows: typing.Callable[[], T_Result],
        remove_trailing_column: typing.Callable[[], T_Result],
        remove_leading_column: typing.Callable[[], T_Result],
        merge_columns: typing.Callable[[], T_Result],
        transpose_matrix: typing.Callable[[], T_Result],
        pivot_matrix: typing.Callable[[], T_Result],
        remove_keyword: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ConverterType.REMOVE_GROUPED_HEADER:
            return remove_grouped_header()
        if self is ConverterType.FILL_EMPTY_ROW:
            return fill_empty_row()
        if self is ConverterType.FILL_EMPTY_COLUMN:
            return fill_empty_column()
        if self is ConverterType.REMOVE_COLUMN_BY_INDEX:
            return remove_column_by_index()
        if self is ConverterType.REMOVE_ROW_BY_INDEX:
            return remove_row_by_index()
        if self is ConverterType.ADD_HEADER_NAME:
            return add_header_name()
        if self is ConverterType.REMOVE_FOOTER:
            return remove_footer()
        if self is ConverterType.REMOVE_HEADER:
            return remove_header()
        if self is ConverterType.REPLACE_ENTRIES:
            return replace_entries()
        if self is ConverterType.SPLIT_CELL:
            return split_cell()
        if self is ConverterType.REMOVE_INVALID_ROWS:
            return remove_invalid_rows()
        if self is ConverterType.REMOVE_TRAILING_COLUMN:
            return remove_trailing_column()
        if self is ConverterType.REMOVE_LEADING_COLUMN:
            return remove_leading_column()
        if self is ConverterType.MERGE_COLUMNS:
            return merge_columns()
        if self is ConverterType.TRANSPOSE_MATRIX:
            return transpose_matrix()
        if self is ConverterType.PIVOT_MATRIX:
            return pivot_matrix()
        if self is ConverterType.REMOVE_KEYWORD:
            return remove_keyword()
