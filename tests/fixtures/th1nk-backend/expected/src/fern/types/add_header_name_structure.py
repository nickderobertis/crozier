

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .header_placement_type import HeaderPlacementType


class AddHeaderNameStructure(UniversalBaseModel):
    """
    This converter replaces the first row of the table with the specified header names.
    If the number of provided header names is less than the number of columns in the table, the remaining columns will not be changed.
    If the number of provided header names is greater than the number of columns in the table, an error will be thrown.

    Two modes are supported:
    1. REPLACE_FIRST_ROW: Replaces the row at a given index with the specified headers.
    2. INSERT_AT_TOP: Shifts the table down by one row and inserts the headers as the new first row.
    The converterType MUST be ADD_HEADER_NAME.
    """

    header_names: typing_extensions.Annotated[
        typing.List[str],
        FieldMetadata(alias="headerNames"),
        pydantic.Field(alias="headerNames", description="The header names"),
    ]
    """
    The header names
    """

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
