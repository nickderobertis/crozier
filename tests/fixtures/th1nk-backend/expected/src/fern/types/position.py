

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Position(UniversalBaseModel):
    row_index: typing_extensions.Annotated[int, FieldMetadata(alias="rowIndex"), pydantic.Field(alias="rowIndex")]
    column_index: typing_extensions.Annotated[
        int, FieldMetadata(alias="columnIndex"), pydantic.Field(alias="columnIndex")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
