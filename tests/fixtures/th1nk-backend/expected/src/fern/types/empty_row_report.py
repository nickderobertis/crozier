

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class EmptyRowReport(UniversalBaseModel):
    """
    This report indicates that the specified row is empty.

    The reportType MUST be EMPTY_ROW.
    """

    row_index: typing_extensions.Annotated[
        typing.List[int], FieldMetadata(alias="rowIndex"), pydantic.Field(alias="rowIndex")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
