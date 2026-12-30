

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .date_values import DateValues
from .double_values import DoubleValues
from .enum_values import EnumValues
from .html_values import HtmlValues
from .integer_values import IntegerValues
from .text_values import TextValues
from .timestamp_values import TimestampValues


class NamedProperty(UniversalBaseModel):
    """
    A typed name-value pair for structured data. The type of the value should be the same as the registered type for the `name` property in the object definition of `objectType`.
    """

    boolean_value: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="booleanValue"), pydantic.Field(alias="booleanValue")
    ] = None
    date_values: typing_extensions.Annotated[
        typing.Optional[DateValues], FieldMetadata(alias="dateValues"), pydantic.Field(alias="dateValues")
    ] = None
    double_values: typing_extensions.Annotated[
        typing.Optional[DoubleValues], FieldMetadata(alias="doubleValues"), pydantic.Field(alias="doubleValues")
    ] = None
    enum_values: typing_extensions.Annotated[
        typing.Optional[EnumValues], FieldMetadata(alias="enumValues"), pydantic.Field(alias="enumValues")
    ] = None
    html_values: typing_extensions.Annotated[
        typing.Optional[HtmlValues], FieldMetadata(alias="htmlValues"), pydantic.Field(alias="htmlValues")
    ] = None
    integer_values: typing_extensions.Annotated[
        typing.Optional[IntegerValues], FieldMetadata(alias="integerValues"), pydantic.Field(alias="integerValues")
    ] = None
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the property. This name should correspond to the name of the property that was registered for object definition in the schema. The maximum allowable length for this property is 256 characters.
    """

    object_values: typing_extensions.Annotated[
        typing.Optional["ObjectValues"], FieldMetadata(alias="objectValues"), pydantic.Field(alias="objectValues")
    ] = None
    text_values: typing_extensions.Annotated[
        typing.Optional[TextValues], FieldMetadata(alias="textValues"), pydantic.Field(alias="textValues")
    ] = None
    timestamp_values: typing_extensions.Annotated[
        typing.Optional[TimestampValues],
        FieldMetadata(alias="timestampValues"),
        pydantic.Field(alias="timestampValues"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .object_values import ObjectValues
from .structured_data_object import StructuredDataObject

update_forward_refs(NamedProperty, ObjectValues=ObjectValues, StructuredDataObject=StructuredDataObject)
