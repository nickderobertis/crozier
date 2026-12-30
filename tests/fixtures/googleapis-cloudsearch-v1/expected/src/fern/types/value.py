

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .date import Date


class Value(UniversalBaseModel):
    """
    Definition of a single value with generic type.
    """

    boolean_value: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="booleanValue"), pydantic.Field(alias="booleanValue")
    ] = None
    date_value: typing_extensions.Annotated[
        typing.Optional[Date], FieldMetadata(alias="dateValue"), pydantic.Field(alias="dateValue")
    ] = None
    double_value: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="doubleValue"), pydantic.Field(alias="doubleValue")
    ] = None
    integer_value: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="integerValue"), pydantic.Field(alias="integerValue")
    ] = None
    string_value: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="stringValue"), pydantic.Field(alias="stringValue")
    ] = None
    timestamp_value: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="timestampValue"), pydantic.Field(alias="timestampValue")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
