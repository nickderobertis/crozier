

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RemoveInvalidRowsStructure(UniversalBaseModel):
    """
    This converter removes invalid rows from the table.
    Invalid rows are defined as the rows of the table which only contain a maximum of threshold invalid values.
    The invalid values are empty cells by default but can be extended using the blacklist properties.

    The converterType MUST be REMOVE_INVALID_ROWS.
    """

    threshold: typing.Optional[int] = pydantic.Field(default=None)
    """
    The maximum number of invalid values in a row to be considered invalid.
    """

    block_list: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="blockList"),
        pydantic.Field(alias="blockList", description="The list of values to be considered invalid."),
    ] = None
    """
    The list of values to be considered invalid.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
