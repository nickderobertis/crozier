

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .header_placement_type import HeaderPlacementType
from .match_type import MatchType
from .split_cell_structure_mode import SplitCellStructureMode


class Base(UniversalBaseModel):
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    A name for the structure.
    This can be used to identify the structure in the UI.
    It can be any string.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    A description for the structure.
    This can be used to provide more information about the structure in the UI.
    It can be any string.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Structure_RemoveGroupedHeader(Base):
    """
    This is the base for all converter structures.
    The converterType is used as a discriminator to determine the specific structure.
    """

    converter_type: typing_extensions.Annotated[
        typing.Literal["REMOVE_GROUPED_HEADER"],
        FieldMetadata(alias="converterType"),
        pydantic.Field(alias="converterType"),
    ] = "REMOVE_GROUPED_HEADER"
    row_index: typing_extensions.Annotated[
        typing.List[int], FieldMetadata(alias="rowIndex"), pydantic.Field(alias="rowIndex")
    ]
    column_index: typing_extensions.Annotated[
        typing.List[int], FieldMetadata(alias="columnIndex"), pydantic.Field(alias="columnIndex")
    ]
    start_row: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="startRow"), pydantic.Field(alias="startRow")
    ] = None
    start_column: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="startColumn"), pydantic.Field(alias="startColumn")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Structure_FillEmptyRow(Base):
    """
    This is the base for all converter structures.
    The converterType is used as a discriminator to determine the specific structure.
    """

    converter_type: typing_extensions.Annotated[
        typing.Literal["FILL_EMPTY_ROW"], FieldMetadata(alias="converterType"), pydantic.Field(alias="converterType")
    ] = "FILL_EMPTY_ROW"
    row_index: typing_extensions.Annotated[
        typing.List[int], FieldMetadata(alias="rowIndex"), pydantic.Field(alias="rowIndex")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Structure_FillEmptyColumn(Base):
    """
    This is the base for all converter structures.
    The converterType is used as a discriminator to determine the specific structure.
    """

    converter_type: typing_extensions.Annotated[
        typing.Literal["FILL_EMPTY_COLUMN"], FieldMetadata(alias="converterType"), pydantic.Field(alias="converterType")
    ] = "FILL_EMPTY_COLUMN"
    column_index: typing_extensions.Annotated[
        typing.List[int], FieldMetadata(alias="columnIndex"), pydantic.Field(alias="columnIndex")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Structure_RemoveColumnByIndex(Base):
    """
    This is the base for all converter structures.
    The converterType is used as a discriminator to determine the specific structure.
    """

    converter_type: typing_extensions.Annotated[
        typing.Literal["REMOVE_COLUMN_BY_INDEX"],
        FieldMetadata(alias="converterType"),
        pydantic.Field(alias="converterType"),
    ] = "REMOVE_COLUMN_BY_INDEX"
    column_index: typing_extensions.Annotated[
        typing.List[int], FieldMetadata(alias="columnIndex"), pydantic.Field(alias="columnIndex")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Structure_RemoveRowByIndex(Base):
    """
    This is the base for all converter structures.
    The converterType is used as a discriminator to determine the specific structure.
    """

    converter_type: typing_extensions.Annotated[
        typing.Literal["REMOVE_ROW_BY_INDEX"],
        FieldMetadata(alias="converterType"),
        pydantic.Field(alias="converterType"),
    ] = "REMOVE_ROW_BY_INDEX"
    row_index: typing_extensions.Annotated[
        typing.List[int], FieldMetadata(alias="rowIndex"), pydantic.Field(alias="rowIndex")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Structure_AddHeaderName(Base):
    """
    This is the base for all converter structures.
    The converterType is used as a discriminator to determine the specific structure.
    """

    converter_type: typing_extensions.Annotated[
        typing.Literal["ADD_HEADER_NAME"], FieldMetadata(alias="converterType"), pydantic.Field(alias="converterType")
    ] = "ADD_HEADER_NAME"
    header_names: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="headerNames"), pydantic.Field(alias="headerNames")
    ]
    header_placement_type: typing_extensions.Annotated[
        HeaderPlacementType, FieldMetadata(alias="headerPlacementType"), pydantic.Field(alias="headerPlacementType")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Structure_RemoveHeader(Base):
    """
    This is the base for all converter structures.
    The converterType is used as a discriminator to determine the specific structure.
    """

    converter_type: typing_extensions.Annotated[
        typing.Literal["REMOVE_HEADER"], FieldMetadata(alias="converterType"), pydantic.Field(alias="converterType")
    ] = "REMOVE_HEADER"
    threshold: typing.Optional[int] = None
    block_list: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="blockList"), pydantic.Field(alias="blockList")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Structure_RemoveFooter(Base):
    """
    This is the base for all converter structures.
    The converterType is used as a discriminator to determine the specific structure.
    """

    converter_type: typing_extensions.Annotated[
        typing.Literal["REMOVE_FOOTER"], FieldMetadata(alias="converterType"), pydantic.Field(alias="converterType")
    ] = "REMOVE_FOOTER"
    threshold: typing.Optional[int] = None
    block_list: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="blockList"), pydantic.Field(alias="blockList")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Structure_ReplaceEntries(Base):
    """
    This is the base for all converter structures.
    The converterType is used as a discriminator to determine the specific structure.
    """

    converter_type: typing_extensions.Annotated[
        typing.Literal["REPLACE_ENTRIES"], FieldMetadata(alias="converterType"), pydantic.Field(alias="converterType")
    ] = "REPLACE_ENTRIES"
    search: typing.Optional[str] = None
    regex_search: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="regexSearch"), pydantic.Field(alias="regexSearch")
    ] = None
    replacement: str
    column_index: typing_extensions.Annotated[
        typing.Optional[typing.List[int]], FieldMetadata(alias="columnIndex"), pydantic.Field(alias="columnIndex")
    ] = None
    start_row: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="startRow"), pydantic.Field(alias="startRow")
    ] = None
    end_row: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="endRow"), pydantic.Field(alias="endRow")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Structure_SplitCell(Base):
    """
    This is the base for all converter structures.
    The converterType is used as a discriminator to determine the specific structure.
    """

    converter_type: typing_extensions.Annotated[
        typing.Literal["SPLIT_CELL"], FieldMetadata(alias="converterType"), pydantic.Field(alias="converterType")
    ] = "SPLIT_CELL"
    column_index: typing_extensions.Annotated[
        int, FieldMetadata(alias="columnIndex"), pydantic.Field(alias="columnIndex")
    ]
    delimiter: typing.Optional[str] = None
    mode: typing.Optional[SplitCellStructureMode] = None
    start_row: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="startRow"), pydantic.Field(alias="startRow")
    ] = None
    end_row: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="endRow"), pydantic.Field(alias="endRow")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Structure_RemoveInvalidRows(Base):
    """
    This is the base for all converter structures.
    The converterType is used as a discriminator to determine the specific structure.
    """

    converter_type: typing_extensions.Annotated[
        typing.Literal["REMOVE_INVALID_ROWS"],
        FieldMetadata(alias="converterType"),
        pydantic.Field(alias="converterType"),
    ] = "REMOVE_INVALID_ROWS"
    threshold: typing.Optional[int] = None
    block_list: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="blockList"), pydantic.Field(alias="blockList")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Structure_RemoveTrailingColumn(Base):
    """
    This is the base for all converter structures.
    The converterType is used as a discriminator to determine the specific structure.
    """

    converter_type: typing_extensions.Annotated[
        typing.Literal["REMOVE_TRAILING_COLUMN"],
        FieldMetadata(alias="converterType"),
        pydantic.Field(alias="converterType"),
    ] = "REMOVE_TRAILING_COLUMN"
    block_list: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="blockList"), pydantic.Field(alias="blockList")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Structure_RemoveLeadingColumn(Base):
    """
    This is the base for all converter structures.
    The converterType is used as a discriminator to determine the specific structure.
    """

    converter_type: typing_extensions.Annotated[
        typing.Literal["REMOVE_LEADING_COLUMN"],
        FieldMetadata(alias="converterType"),
        pydantic.Field(alias="converterType"),
    ] = "REMOVE_LEADING_COLUMN"
    block_list: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="blockList"), pydantic.Field(alias="blockList")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Structure_MergeColumns(Base):
    """
    This is the base for all converter structures.
    The converterType is used as a discriminator to determine the specific structure.
    """

    converter_type: typing_extensions.Annotated[
        typing.Literal["MERGE_COLUMNS"], FieldMetadata(alias="converterType"), pydantic.Field(alias="converterType")
    ] = "MERGE_COLUMNS"
    column_index: typing_extensions.Annotated[
        typing.List[int], FieldMetadata(alias="columnIndex"), pydantic.Field(alias="columnIndex")
    ]
    header_name: typing_extensions.Annotated[str, FieldMetadata(alias="headerName"), pydantic.Field(alias="headerName")]
    precedence_order: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="precedenceOrder"),
        pydantic.Field(alias="precedenceOrder"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Structure_TransposeMatrix(Base):
    """
    This is the base for all converter structures.
    The converterType is used as a discriminator to determine the specific structure.
    """

    converter_type: typing_extensions.Annotated[
        typing.Literal["TRANSPOSE_MATRIX"], FieldMetadata(alias="converterType"), pydantic.Field(alias="converterType")
    ] = "TRANSPOSE_MATRIX"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Structure_PivotMatrix(Base):
    """
    This is the base for all converter structures.
    The converterType is used as a discriminator to determine the specific structure.
    """

    converter_type: typing_extensions.Annotated[
        typing.Literal["PIVOT_MATRIX"], FieldMetadata(alias="converterType"), pydantic.Field(alias="converterType")
    ] = "PIVOT_MATRIX"
    pivot_field: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.List[int]]],
        FieldMetadata(alias="pivotField"),
        pydantic.Field(alias="pivotField"),
    ] = None
    block_indices: typing_extensions.Annotated[
        typing.Optional[typing.List[int]], FieldMetadata(alias="blockIndices"), pydantic.Field(alias="blockIndices")
    ] = None
    keys_to_carry_forward: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="keysToCarryForward"),
        pydantic.Field(alias="keysToCarryForward"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Structure_RemoveKeyword(Base):
    """
    This is the base for all converter structures.
    The converterType is used as a discriminator to determine the specific structure.
    """

    converter_type: typing_extensions.Annotated[
        typing.Literal["REMOVE_KEYWORD"], FieldMetadata(alias="converterType"), pydantic.Field(alias="converterType")
    ] = "REMOVE_KEYWORD"
    keywords: typing.Optional[typing.List[str]] = None
    remove_rows: typing_extensions.Annotated[
        bool, FieldMetadata(alias="removeRows"), pydantic.Field(alias="removeRows")
    ]
    remove_columns: typing_extensions.Annotated[
        bool, FieldMetadata(alias="removeColumns"), pydantic.Field(alias="removeColumns")
    ]
    ignore_case: typing_extensions.Annotated[
        bool, FieldMetadata(alias="ignoreCase"), pydantic.Field(alias="ignoreCase")
    ]
    match_type: typing_extensions.Annotated[
        MatchType, FieldMetadata(alias="matchType"), pydantic.Field(alias="matchType")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


Structure = typing_extensions.Annotated[
    typing.Union[
        Structure_RemoveGroupedHeader,
        Structure_FillEmptyRow,
        Structure_FillEmptyColumn,
        Structure_RemoveColumnByIndex,
        Structure_RemoveRowByIndex,
        Structure_AddHeaderName,
        Structure_RemoveHeader,
        Structure_RemoveFooter,
        Structure_ReplaceEntries,
        Structure_SplitCell,
        Structure_RemoveInvalidRows,
        Structure_RemoveTrailingColumn,
        Structure_RemoveLeadingColumn,
        Structure_MergeColumns,
        Structure_TransposeMatrix,
        Structure_PivotMatrix,
        Structure_RemoveKeyword,
    ],
    pydantic.Field(discriminator="converter_type"),
]
