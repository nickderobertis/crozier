

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoodocSemanticLabelTableCellDetails(UniversalBaseModel):
    """
    If Appearance is TABLE_CELL:
    """

    column: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="Column"), pydantic.Field(alias="Column")
    ] = None
    column_span: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="ColumnSpan"), pydantic.Field(alias="ColumnSpan")
    ] = None
    row: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="Row"),
        pydantic.Field(alias="Row", description="Row and Column are 0-based"),
    ] = None
    """
    Row and Column are 0-based
    """

    row_span: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="RowSpan"), pydantic.Field(alias="RowSpan")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
