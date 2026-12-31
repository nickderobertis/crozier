

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GroupedHeaderReport(UniversalBaseModel):
    """
    This report indicates that the table contains a grouped header.
    The parameters describe the guessed location of the grouped header.

    The reportType MUST be GROUPED_HEADER.
    """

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
