

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RemoveRowByIndexStructure(UniversalBaseModel):
    """
    This converter removes the specified rows from the table.
    If the specified row index is out of bounds, an error will be thrown.

    The converterType MUST be REMOVE_ROW_BY_INDEX.
    """

    row_index: typing_extensions.Annotated[
        typing.List[int],
        FieldMetadata(alias="rowIndex"),
        pydantic.Field(alias="rowIndex", description="The indices of the rows to remove"),
    ]
    """
    The indices of the rows to remove
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
