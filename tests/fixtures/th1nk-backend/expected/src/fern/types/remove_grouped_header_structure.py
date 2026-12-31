

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RemoveGroupedHeaderStructure(UniversalBaseModel):
    """
    This converter restructures the table to remove the grouped header.

    The rowIndex list contains the row indices of the grouped header rows.
    This can be used to describe grouped headers at the top of the table.
    Rows above the grouped header are not allowed, thus the first index in the rowIndex list has to be 0.

    The columnIndex list contains the column indices of the grouped header columns.
    Column indices can be used to describe grouped headers at the left of the table.
    All columns to the left of the lowest column index are removed.

    The properties startRow and startColumn can be used to specify the topmost and leftmost cell data points below and to the left of the grouped header.
    The startRow and startColumn properties are optional and default to below last rowIndex and to the right of the last columnIndex.

    The converterType MUST be REMOVE_GROUPED_HEADER.
    """

    row_index: typing_extensions.Annotated[
        typing.List[int],
        FieldMetadata(alias="rowIndex"),
        pydantic.Field(
            alias="rowIndex",
            description="The indices of the rows that are part of the grouped header at the top of the table.",
        ),
    ]
    """
    The indices of the rows that are part of the grouped header at the top of the table.
    """

    column_index: typing_extensions.Annotated[
        typing.List[int],
        FieldMetadata(alias="columnIndex"),
        pydantic.Field(
            alias="columnIndex",
            description="The indices of the columns that are part of the grouped header at the left of the table.",
        ),
    ]
    """
    The indices of the columns that are part of the grouped header at the left of the table.
    """

    start_row: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="startRow"),
        pydantic.Field(alias="startRow", description="The index of the first data row below the grouped header."),
    ] = None
    """
    The index of the first data row below the grouped header.
    """

    start_column: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="startColumn"),
        pydantic.Field(
            alias="startColumn", description="The index of the first data column to the right of the grouped header."
        ),
    ] = None
    """
    The index of the first data column to the right of the grouped header.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
