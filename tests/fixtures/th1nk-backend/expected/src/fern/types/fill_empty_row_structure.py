

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class FillEmptyRowStructure(UniversalBaseModel):
    """
    This converter fills empty cells in the specified rows.
    It iterates through each specified row and fills empty cells with the value from the last non-empty cell.
    If there are no non-empty cells in the row an error will be thrown.
    This converter expects a non-empty cell at the beginning of each specified row.

    The converterType MUST be FILL_EMPTY_ROW.
    """

    row_index: typing_extensions.Annotated[
        typing.List[int],
        FieldMetadata(alias="rowIndex"),
        pydantic.Field(alias="rowIndex", description="The indices of the rows to fill"),
    ]
    """
    The indices of the rows to fill
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
