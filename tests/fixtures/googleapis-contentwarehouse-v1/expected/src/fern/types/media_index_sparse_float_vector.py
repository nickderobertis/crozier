

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class MediaIndexSparseFloatVector(UniversalBaseModel):
    columns: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Parallel arrays of column / value. Exactly one of those columns vector should be set. Columns must be in monotonically increasing order.
    """

    columns_int16: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="columnsInt16"), pydantic.Field(alias="columnsInt16")
    ] = None
    columns_int32: typing_extensions.Annotated[
        typing.Optional[typing.List[int]], FieldMetadata(alias="columnsInt32"), pydantic.Field(alias="columnsInt32")
    ] = None
    columns_int64: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="columnsInt64"),
        pydantic.Field(alias="columnsInt64", description="Columns are fixed integers, used for accelerated parse."),
    ] = None
    """
    Columns are fixed integers, used for accelerated parse.
    """

    columns_int8: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="columnsInt8"), pydantic.Field(alias="columnsInt8")
    ] = None
    values: typing.Optional[typing.List[float]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
