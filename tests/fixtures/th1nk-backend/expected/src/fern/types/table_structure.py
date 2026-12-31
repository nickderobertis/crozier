

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .structure import Structure


class TableStructure(UniversalBaseModel):
    """
    This is a table structure.
    It contains all structures and their information needed to convert a table.
    The properties endRow and endColumn can be used to cut off rows and columns at the end of the table.
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The ID of the table structure.
    """

    name: str = pydantic.Field()
    """
    The name of the table structure.
    This is an arbitrary string.
    """

    structures: typing.List[Structure] = pydantic.Field()
    """
    The list of structures in the table structure.
    """

    end_row: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="endRow"),
        pydantic.Field(
            alias="endRow",
            description="The last zero-based row index of the table.\nAll rows after this index are removed.\nIf this property is not set, all rows are kept.",
        ),
    ] = None
    """
    The last zero-based row index of the table.
    All rows after this index are removed.
    If this property is not set, all rows are kept.
    """

    end_column: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="endColumn"),
        pydantic.Field(
            alias="endColumn",
            description="The last zero-based column index of the table.\nAll columns after this index are removed.\nIf this property is not set, all columns are kept.",
        ),
    ] = None
    """
    The last zero-based column index of the table.
    All columns after this index are removed.
    If this property is not set, all columns are kept.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
