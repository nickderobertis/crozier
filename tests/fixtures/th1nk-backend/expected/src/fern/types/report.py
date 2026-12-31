

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .column_type_mismatch import ColumnTypeMismatch
from .position import Position


class Report_ColumnTypeMismatch(UniversalBaseModel):
    report_type: typing_extensions.Annotated[
        typing.Literal["COLUMN_TYPE_MISMATCH"], FieldMetadata(alias="reportType"), pydantic.Field(alias="reportType")
    ] = "COLUMN_TYPE_MISMATCH"
    mismatches: typing.List[ColumnTypeMismatch]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Report_GroupedHeader(UniversalBaseModel):
    report_type: typing_extensions.Annotated[
        typing.Literal["GROUPED_HEADER"], FieldMetadata(alias="reportType"), pydantic.Field(alias="reportType")
    ] = "GROUPED_HEADER"
    row_index: typing_extensions.Annotated[
        typing.List[int], FieldMetadata(alias="rowIndex"), pydantic.Field(alias="rowIndex")
    ]
    column_index: typing_extensions.Annotated[
        typing.List[int], FieldMetadata(alias="columnIndex"), pydantic.Field(alias="columnIndex")
    ]
    start_row: typing_extensions.Annotated[int, FieldMetadata(alias="startRow"), pydantic.Field(alias="startRow")]
    start_column: typing_extensions.Annotated[
        int, FieldMetadata(alias="startColumn"), pydantic.Field(alias="startColumn")
    ]
    rows_to_fill: typing_extensions.Annotated[
        typing.List[int], FieldMetadata(alias="rowsToFill"), pydantic.Field(alias="rowsToFill")
    ]
    columns_to_fill: typing_extensions.Annotated[
        typing.List[int], FieldMetadata(alias="columnsToFill"), pydantic.Field(alias="columnsToFill")
    ]
    header_names: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="headerNames"), pydantic.Field(alias="headerNames")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Report_EmptyHeader(UniversalBaseModel):
    report_type: typing_extensions.Annotated[
        typing.Literal["EMPTY_HEADER"], FieldMetadata(alias="reportType"), pydantic.Field(alias="reportType")
    ] = "EMPTY_HEADER"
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


class Report_EmptyRow(UniversalBaseModel):
    report_type: typing_extensions.Annotated[
        typing.Literal["EMPTY_ROW"], FieldMetadata(alias="reportType"), pydantic.Field(alias="reportType")
    ] = "EMPTY_ROW"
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


class Report_EmptyColumn(UniversalBaseModel):
    report_type: typing_extensions.Annotated[
        typing.Literal["EMPTY_COLUMN"], FieldMetadata(alias="reportType"), pydantic.Field(alias="reportType")
    ] = "EMPTY_COLUMN"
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


class Report_SameAsHeader(UniversalBaseModel):
    report_type: typing_extensions.Annotated[
        typing.Literal["SAME_AS_HEADER"], FieldMetadata(alias="reportType"), pydantic.Field(alias="reportType")
    ] = "SAME_AS_HEADER"
    cells: typing.Optional[typing.List[Position]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Report_MissingEntry(UniversalBaseModel):
    report_type: typing_extensions.Annotated[
        typing.Literal["MISSING_ENTRY"], FieldMetadata(alias="reportType"), pydantic.Field(alias="reportType")
    ] = "MISSING_ENTRY"
    cells: typing.Optional[typing.List[Position]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Report_MergeableColumns(UniversalBaseModel):
    report_type: typing_extensions.Annotated[
        typing.Literal["MERGEABLE_COLUMNS"], FieldMetadata(alias="reportType"), pydantic.Field(alias="reportType")
    ] = "MERGEABLE_COLUMNS"
    mergeables: typing.Optional[typing.List[int]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Report_SplitRow(UniversalBaseModel):
    report_type: typing_extensions.Annotated[
        typing.Literal["SPLIT_ROW"], FieldMetadata(alias="reportType"), pydantic.Field(alias="reportType")
    ] = "SPLIT_ROW"
    column_index: typing_extensions.Annotated[
        int, FieldMetadata(alias="columnIndex"), pydantic.Field(alias="columnIndex")
    ]
    delimiter: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Report_Sum(UniversalBaseModel):
    report_type: typing_extensions.Annotated[
        typing.Literal["SUM"], FieldMetadata(alias="reportType"), pydantic.Field(alias="reportType")
    ] = "SUM"
    row_index: typing_extensions.Annotated[
        typing.List[int], FieldMetadata(alias="rowIndex"), pydantic.Field(alias="rowIndex")
    ]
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


class Report_TransposeMatrix(UniversalBaseModel):
    report_type: typing_extensions.Annotated[
        typing.Literal["TRANSPOSE_MATRIX"], FieldMetadata(alias="reportType"), pydantic.Field(alias="reportType")
    ] = "TRANSPOSE_MATRIX"
    detected: bool

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


Report = typing_extensions.Annotated[
    typing.Union[
        Report_ColumnTypeMismatch,
        Report_GroupedHeader,
        Report_EmptyHeader,
        Report_EmptyRow,
        Report_EmptyColumn,
        Report_SameAsHeader,
        Report_MissingEntry,
        Report_MergeableColumns,
        Report_SplitRow,
        Report_Sum,
        Report_TransposeMatrix,
    ],
    pydantic.Field(discriminator="report_type"),
]
