

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SplitRowReport(UniversalBaseModel):
    """
    This report indicates that the specified row can be split into multiple rows.

    The reportType MUST be SPLIT_ROW.
    """

    column_index: typing_extensions.Annotated[
        int, FieldMetadata(alias="columnIndex"), pydantic.Field(alias="columnIndex")
    ]
    delimiter: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
