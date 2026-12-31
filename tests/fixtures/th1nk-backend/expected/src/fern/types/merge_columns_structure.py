

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class MergeColumnsStructure(UniversalBaseModel):
    """
    This converter merges the specified columns into a single column.
    The new column will be at the lowest index of the specified columns.
    The new column will have the specified header name.
    If there are multiple non-empty cells in the specified columns, the non-empty cell with the lowest index will be used.
    If you want to change that, you can use the precedenceOrder property.
    The precedenceOrder property specifies the order in which the cells will be checked for non-empty values.
    If not all specified columns are in the precedenceOrder, the remaining columns will be checked after the precedenceOrder.
    If there are indices in the precedenceOrder that are not in the specified columns, an error will the thrown.
    If there are no non-empty cells in the specified columns the cell will be empty.

    The converterType MUST be MERGE_COLUMNS.
    """

    column_index: typing_extensions.Annotated[
        typing.List[int],
        FieldMetadata(alias="columnIndex"),
        pydantic.Field(alias="columnIndex", description="The indices of the columns to merge"),
    ]
    """
    The indices of the columns to merge
    """

    header_name: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="headerName"),
        pydantic.Field(alias="headerName", description="The name of the new column"),
    ]
    """
    The name of the new column
    """

    precedence_order: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="precedenceOrder"),
        pydantic.Field(
            alias="precedenceOrder", description="The order in which the cells will be checked for non-empty values"
        ),
    ] = None
    """
    The order in which the cells will be checked for non-empty values
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
