

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata


class RepositoryWebrefCompactKgValue(UniversalBaseModel):
    """
    Analog to freebase::Value TODO(b/144526840) This representation has several quality and performance issues. Next available tag number: 12
    """

    bool_value: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="boolValue"),
        pydantic.Field(alias="boolValue", description="Present when value is bool."),
    ] = None
    """
    Present when value is bool.
    """

    compound_value: typing_extensions.Annotated[
        typing.Optional["RepositoryWebrefCompactKgTopic"],
        FieldMetadata(alias="compoundValue"),
        pydantic.Field(
            alias="compoundValue",
            description='Compound values are those that contain either a number of simple valued facets (such as a latitude/longitude pair), or "mediator" topics representing multi-dimensional relationships between topics. See metaweb/data/topictable/topic.proto for more details.',
        ),
    ] = None
    """
    Compound values are those that contain either a number of simple valued facets (such as a latitude/longitude pair), or "mediator" topics representing multi-dimensional relationships between topics. See metaweb/data/topictable/topic.proto for more details.
    """

    datetime_value: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="datetimeValue"),
        pydantic.Field(alias="datetimeValue", description="Present when value is datetime."),
    ] = None
    """
    Present when value is datetime.
    """

    enum_value: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="enumValue"),
        pydantic.Field(alias="enumValue", description="Present when value is enum."),
    ] = None
    """
    Present when value is enum.
    """

    float_value: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="floatValue"),
        pydantic.Field(alias="floatValue", description="Present when value is float."),
    ] = None
    """
    Present when value is float.
    """

    id_value: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="idValue"),
        pydantic.Field(alias="idValue", description="Present when value is an id."),
    ] = None
    """
    Present when value is an id.
    """

    int_value: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="intValue"),
        pydantic.Field(alias="intValue", description="Present when value is int."),
    ] = None
    """
    Present when value is int.
    """

    serialized_proto_value: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="serializedProtoValue"),
        pydantic.Field(alias="serializedProtoValue", description="Present when value is a serialized protocol buffer."),
    ] = None
    """
    Present when value is a serialized protocol buffer.
    """

    text_value: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="textValue"),
        pydantic.Field(alias="textValue", description="Present when value is text."),
    ] = None
    """
    Present when value is text.
    """

    uri_value: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="uriValue"),
        pydantic.Field(alias="uriValue", description="Present when value is URI."),
    ] = None
    """
    Present when value is URI.
    """

    uri_value_fprint32: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="uriValueFprint32"),
        pydantic.Field(
            alias="uriValueFprint32",
            description="32-bit fprint of uri. Can be used instead of `uri_value` to save space. See `GetNormalizedUriFprint32()`.",
        ),
    ] = None
    """
    32-bit fprint of uri. Can be used instead of `uri_value` to save space. See `GetNormalizedUriFprint32()`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .repository_webref_compact_kg_property_value import RepositoryWebrefCompactKgPropertyValue
from .repository_webref_compact_kg_topic import RepositoryWebrefCompactKgTopic

update_forward_refs(
    RepositoryWebrefCompactKgValue,
    RepositoryWebrefCompactKgPropertyValue=RepositoryWebrefCompactKgPropertyValue,
    RepositoryWebrefCompactKgTopic=RepositoryWebrefCompactKgTopic,
)
