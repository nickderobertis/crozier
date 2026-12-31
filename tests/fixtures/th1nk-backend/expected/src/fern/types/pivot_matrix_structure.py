

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PivotMatrixStructure(UniversalBaseModel):
    """
    This converter remove certain columns from a pivot matrix based on their indices.

    In addition, the converter supports the definition of block indices to separate logical data blocks
    within the matrix. This is particularly helpful if several pivot structures
    occur one after the other in a table.

    The 'keysToCarryForward' field can be used to specify certain column names whose
    values are to be carried forward automatically from previous rows when empty cells occur
    (so-called "carry forward").

    Notes:
    - ‘columnIndex’ is a list of the column indices to be removed. An invalid index leads to an error.
    - ‘blockIndices’ defines the rows at which new data blocks start (default: [0]).
    - 'keysToCarryForward' contains the column names where missing values are to be filled in.

    The converterType MUST be PIVOT_MATRIX.
    """

    pivot_field: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.List[int]]],
        FieldMetadata(alias="pivotField"),
        pydantic.Field(alias="pivotField"),
    ] = None
    block_indices: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="blockIndices"),
        pydantic.Field(alias="blockIndices", description="Indices that define the start of new data blocks"),
    ] = None
    """
    Indices that define the start of new data blocks
    """

    keys_to_carry_forward: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="keysToCarryForward"),
        pydantic.Field(
            alias="keysToCarryForward", description="Column names whose values should be carried forward if empty"
        ),
    ] = None
    """
    Column names whose values should be carried forward if empty
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
