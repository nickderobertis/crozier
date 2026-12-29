

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .type import Type


class Schema(UniversalBaseModel):
    """
    Schema is used to define the format of input/output data.

    Represents a select subset of an [OpenAPI 3.0 schema
    object](https://spec.openapis.org/oas/v3.0.3#schema-object). More fields may
    be added in the future as needed.
    """

    additional_properties: typing_extensions.Annotated[
        typing.Optional[typing.Any],
        FieldMetadata(alias="additionalProperties"),
        pydantic.Field(
            alias="additionalProperties",
            description="Optional. Can either be a boolean or an object; controls the presence of additional properties.",
        ),
    ] = None
    """
    Optional. Can either be a boolean or an object; controls the presence of additional properties.
    """

    defs: typing.Optional[typing.Dict[str, typing.Optional["Schema"]]] = pydantic.Field(default=None)
    """
    Optional. A map of definitions for use by `ref` Only allowed at the root of the schema.
    """

    ref: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional. Allows indirect references between schema nodes. The value should be a valid reference to a child of the root `defs`. For example, the following schema defines a reference to a schema node named "Pet": type: object properties: pet: ref: #/defs/Pet defs: Pet: type: object properties: name: type: string The value of the "pet" property is a reference to the schema node named "Pet". See details in https://json-schema.org/understanding-json-schema/structuring
    """

    any_of: typing_extensions.Annotated[
        typing.Optional[typing.List["Schema"]],
        FieldMetadata(alias="anyOf"),
        pydantic.Field(
            alias="anyOf",
            description="Optional. The instance must be valid against any (one or more) of the subschemas listed in `any_of`.",
        ),
    ] = None
    """
    Optional. The instance must be valid against any (one or more) of the subschemas listed in `any_of`.
    """

    default: typing.Optional[typing.Any] = pydantic.Field(default=None)
    """
    Optional. Default value to use if the field is not specified.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional. Describes the data. The model uses this field to understand the purpose of the schema and how to use it. It is a best practice to provide a clear and descriptive explanation for the schema and its properties here, rather than in the prompt.
    """

    enum: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Optional. Possible values of the field. This field can be used to restrict a value to a fixed set of values. To mark a field as an enum, set `format` to `enum` and provide the list of possible values in `enum`. For example: 1. To define directions: `{type:STRING, format:enum, enum:["EAST", "NORTH", "SOUTH", "WEST"]}` 2. To define apartment numbers: `{type:INTEGER, format:enum, enum:["101", "201", "301"]}`
    """

    example: typing.Optional[typing.Any] = pydantic.Field(default=None)
    """
    Optional. Example of an instance of this schema.
    """

    format: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional. The format of the data. For `NUMBER` type, format can be `float` or `double`. For `INTEGER` type, format can be `int32` or `int64`. For `STRING` type, format can be `email`, `byte`, `date`, `date-time`, `password`, and other formats to further refine the data type.
    """

    items: typing.Optional["Schema"] = pydantic.Field(default=None)
    """
    Optional. If type is `ARRAY`, `items` specifies the schema of elements in the array.
    """

    max_items: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="maxItems"),
        pydantic.Field(
            alias="maxItems",
            description="Optional. If type is `ARRAY`, `max_items` specifies the maximum number of items in an array.",
        ),
    ] = None
    """
    Optional. If type is `ARRAY`, `max_items` specifies the maximum number of items in an array.
    """

    max_length: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="maxLength"),
        pydantic.Field(
            alias="maxLength",
            description="Optional. If type is `STRING`, `max_length` specifies the maximum length of the string.",
        ),
    ] = None
    """
    Optional. If type is `STRING`, `max_length` specifies the maximum length of the string.
    """

    max_properties: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="maxProperties"),
        pydantic.Field(
            alias="maxProperties",
            description="Optional. If type is `OBJECT`, `max_properties` specifies the maximum number of properties that can be provided.",
        ),
    ] = None
    """
    Optional. If type is `OBJECT`, `max_properties` specifies the maximum number of properties that can be provided.
    """

    maximum: typing.Optional[float] = pydantic.Field(default=None)
    """
    Optional. If type is `INTEGER` or `NUMBER`, `maximum` specifies the maximum allowed value.
    """

    min_items: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="minItems"),
        pydantic.Field(
            alias="minItems",
            description="Optional. If type is `ARRAY`, `min_items` specifies the minimum number of items in an array.",
        ),
    ] = None
    """
    Optional. If type is `ARRAY`, `min_items` specifies the minimum number of items in an array.
    """

    min_length: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="minLength"),
        pydantic.Field(
            alias="minLength",
            description="Optional. If type is `STRING`, `min_length` specifies the minimum length of the string.",
        ),
    ] = None
    """
    Optional. If type is `STRING`, `min_length` specifies the minimum length of the string.
    """

    min_properties: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="minProperties"),
        pydantic.Field(
            alias="minProperties",
            description="Optional. If type is `OBJECT`, `min_properties` specifies the minimum number of properties that can be provided.",
        ),
    ] = None
    """
    Optional. If type is `OBJECT`, `min_properties` specifies the minimum number of properties that can be provided.
    """

    minimum: typing.Optional[float] = pydantic.Field(default=None)
    """
    Optional. If type is `INTEGER` or `NUMBER`, `minimum` specifies the minimum allowed value.
    """

    nullable: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Optional. Indicates if the value of this field can be null.
    """

    pattern: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional. If type is `STRING`, `pattern` specifies a regular expression that the string must match.
    """

    properties: typing.Optional[typing.Dict[str, typing.Optional["Schema"]]] = pydantic.Field(default=None)
    """
    Optional. If type is `OBJECT`, `properties` is a map of property names to schema definitions for each property of the object.
    """

    property_ordering: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="propertyOrdering"),
        pydantic.Field(
            alias="propertyOrdering",
            description="Optional. Order of properties displayed or used where order matters. This is not a standard field in OpenAPI specification, but can be used to control the order of properties.",
        ),
    ] = None
    """
    Optional. Order of properties displayed or used where order matters. This is not a standard field in OpenAPI specification, but can be used to control the order of properties.
    """

    required: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Optional. If type is `OBJECT`, `required` lists the names of properties that must be present.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional. Title for the schema.
    """

    type: typing.Optional[Type] = pydantic.Field(default=None)
    """
    Optional. Data type of the schema field.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(Schema)
