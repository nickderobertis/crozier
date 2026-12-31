

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RemoveColumnByIndexStructure(UniversalBaseModel):
    """
    This converter removes the specified columns from the table.
    If the specified column index is out of bounds, an error will be thrown.

    The converterType MUST be REMOVE_COLUMN_BY_INDEX.
    """

    column_index: typing_extensions.Annotated[
        typing.List[int],
        FieldMetadata(alias="columnIndex"),
        pydantic.Field(alias="columnIndex", description="The indices of the columns to remove"),
    ]
    """
    The indices of the columns to remove
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
