

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class FilterSortRange(UniversalBaseModel):
    ascending: typing.Optional[bool] = None
    min_a: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="minA"), pydantic.Field(alias="minA")
    ] = None
    min_b: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="minB"), pydantic.Field(alias="minB")
    ] = None
    max_a: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="maxA"), pydantic.Field(alias="maxA")
    ] = None
    max_b: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="maxB"), pydantic.Field(alias="maxB")
    ] = None
    keyword: typing.Optional[str] = None
    value: typing.Optional[float] = None
    byte_value: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="byteValue"), pydantic.Field(alias="byteValue")
    ] = None
    start_date_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="startDateTime"), pydantic.Field(alias="startDateTime")
    ] = None
    end_date_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="endDateTime"), pydantic.Field(alias="endDateTime")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
