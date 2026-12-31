

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .split_cell_structure_mode import SplitCellStructureMode


class SplitCellStructure(UniversalBaseModel):
    """
    This converter splits the entries in the specified column into multiple rows or columns.
    The entries will be split by the specified delimiter.
    The delimiter is a line break by default.
    The new rows or columns will replace the original row or column.
    If the specified column index is out of bounds, an error will be thrown.
    If the specified delimiter is not found in the entry, the entry will not be split.
    If the specified startRow is greater than the endRow, an error will be thrown.
    If the specified startRow is out of bounds, an error will be thrown.
    If the specified endRow is out of bounds, an error will be thrown.

      The converterType MUST be SPLIT_ROW.
    """

    column_index: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="columnIndex"),
        pydantic.Field(alias="columnIndex", description="The index of the column with the entries to split"),
    ]
    """
    The index of the column with the entries to split
    """

    delimiter: typing.Optional[str] = pydantic.Field(default=None)
    """
    The delimiter to split the entries by.
    Line break by default.
    """

    mode: typing.Optional[SplitCellStructureMode] = pydantic.Field(default=None)
    """
    The mode to split the entries.
    Can be either 'row' or 'column'.
    'row' will split the entries into multiple rows.
    'column' will split the entries into multiple columns.
    """

    start_row: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="startRow"),
        pydantic.Field(alias="startRow", description="The start row index of the area to split (inclusive)."),
    ] = None
    """
    The start row index of the area to split (inclusive).
    """

    end_row: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="endRow"),
        pydantic.Field(alias="endRow", description="The end row index of the area to split (exclusive)."),
    ] = None
    """
    The end row index of the area to split (exclusive).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
