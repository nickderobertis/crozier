

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .boolean_property_options import BooleanPropertyOptions
from .date_property_options import DatePropertyOptions
from .double_property_options import DoublePropertyOptions
from .enum_property_options import EnumPropertyOptions
from .html_property_options import HtmlPropertyOptions
from .integer_property_options import IntegerPropertyOptions
from .property_display_options import PropertyDisplayOptions
from .text_property_options import TextPropertyOptions
from .timestamp_property_options import TimestampPropertyOptions


class PropertyDefinition(UniversalBaseModel):
    """
    The definition of a property within an object.
    """

    boolean_property_options: typing_extensions.Annotated[
        typing.Optional[BooleanPropertyOptions],
        FieldMetadata(alias="booleanPropertyOptions"),
        pydantic.Field(alias="booleanPropertyOptions"),
    ] = None
    date_property_options: typing_extensions.Annotated[
        typing.Optional[DatePropertyOptions],
        FieldMetadata(alias="datePropertyOptions"),
        pydantic.Field(alias="datePropertyOptions"),
    ] = None
    display_options: typing_extensions.Annotated[
        typing.Optional[PropertyDisplayOptions],
        FieldMetadata(alias="displayOptions"),
        pydantic.Field(
            alias="displayOptions",
            description="The options that determine how the property is displayed in the Cloud Search results page if it's specified to be displayed in the object's display options.",
        ),
    ] = None
    """
    The options that determine how the property is displayed in the Cloud Search results page if it's specified to be displayed in the object's display options.
    """

    double_property_options: typing_extensions.Annotated[
        typing.Optional[DoublePropertyOptions],
        FieldMetadata(alias="doublePropertyOptions"),
        pydantic.Field(alias="doublePropertyOptions"),
    ] = None
    enum_property_options: typing_extensions.Annotated[
        typing.Optional[EnumPropertyOptions],
        FieldMetadata(alias="enumPropertyOptions"),
        pydantic.Field(alias="enumPropertyOptions"),
    ] = None
    html_property_options: typing_extensions.Annotated[
        typing.Optional[HtmlPropertyOptions],
        FieldMetadata(alias="htmlPropertyOptions"),
        pydantic.Field(alias="htmlPropertyOptions"),
    ] = None
    integer_property_options: typing_extensions.Annotated[
        typing.Optional[IntegerPropertyOptions],
        FieldMetadata(alias="integerPropertyOptions"),
        pydantic.Field(alias="integerPropertyOptions"),
    ] = None
    is_facetable: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isFacetable"),
        pydantic.Field(
            alias="isFacetable",
            description="Indicates that the property can be used for generating facets. Cannot be true for properties whose type is object. IsReturnable must be true to set this option. Only supported for boolean, enum, integer, and text properties.",
        ),
    ] = None
    """
    Indicates that the property can be used for generating facets. Cannot be true for properties whose type is object. IsReturnable must be true to set this option. Only supported for boolean, enum, integer, and text properties.
    """

    is_repeatable: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isRepeatable"),
        pydantic.Field(
            alias="isRepeatable",
            description="Indicates that multiple values are allowed for the property. For example, a document only has one description but can have multiple comments. Cannot be true for properties whose type is a boolean. If set to false, properties that contain more than one value cause the indexing request for that item to be rejected.",
        ),
    ] = None
    """
    Indicates that multiple values are allowed for the property. For example, a document only has one description but can have multiple comments. Cannot be true for properties whose type is a boolean. If set to false, properties that contain more than one value cause the indexing request for that item to be rejected.
    """

    is_returnable: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isReturnable"),
        pydantic.Field(
            alias="isReturnable",
            description="Indicates that the property identifies data that should be returned in search results via the Query API. If set to *true*, indicates that Query API users can use matching property fields in results. However, storing fields requires more space allocation and uses more bandwidth for search queries, which impacts performance over large datasets. Set to *true* here only if the field is needed for search results. Cannot be true for properties whose type is an object.",
        ),
    ] = None
    """
    Indicates that the property identifies data that should be returned in search results via the Query API. If set to *true*, indicates that Query API users can use matching property fields in results. However, storing fields requires more space allocation and uses more bandwidth for search queries, which impacts performance over large datasets. Set to *true* here only if the field is needed for search results. Cannot be true for properties whose type is an object.
    """

    is_sortable: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isSortable"),
        pydantic.Field(
            alias="isSortable",
            description="Indicates that the property can be used for sorting. Cannot be true for properties that are repeatable. Cannot be true for properties whose type is object. IsReturnable must be true to set this option. Only supported for boolean, date, double, integer, and timestamp properties.",
        ),
    ] = None
    """
    Indicates that the property can be used for sorting. Cannot be true for properties that are repeatable. Cannot be true for properties whose type is object. IsReturnable must be true to set this option. Only supported for boolean, date, double, integer, and timestamp properties.
    """

    is_suggestable: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isSuggestable"),
        pydantic.Field(
            alias="isSuggestable",
            description="Indicates that the property can be used for generating query suggestions.",
        ),
    ] = None
    """
    Indicates that the property can be used for generating query suggestions.
    """

    is_wildcard_searchable: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isWildcardSearchable"),
        pydantic.Field(
            alias="isWildcardSearchable",
            description="Indicates that users can perform wildcard search for this property. Only supported for Text properties. IsReturnable must be true to set this option. In a given datasource maximum of 5 properties can be marked as is_wildcard_searchable. For more details, see [Define object properties](https://developers.google.com/cloud-search/docs/guides/schema-guide#properties)",
        ),
    ] = None
    """
    Indicates that users can perform wildcard search for this property. Only supported for Text properties. IsReturnable must be true to set this option. In a given datasource maximum of 5 properties can be marked as is_wildcard_searchable. For more details, see [Define object properties](https://developers.google.com/cloud-search/docs/guides/schema-guide#properties)
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the property. Item indexing requests sent to the Indexing API should set the property name equal to this value. For example, if name is *subject_line*, then indexing requests for document items with subject fields should set the name for that field equal to *subject_line*. Use the name as the identifier for the object property. Once registered as a property for an object, you cannot re-use this name for another property within that object. The name must start with a letter and can only contain letters (A-Z, a-z) or numbers (0-9). The maximum length is 256 characters.
    """

    object_property_options: typing_extensions.Annotated[
        typing.Optional["ObjectPropertyOptions"],
        FieldMetadata(alias="objectPropertyOptions"),
        pydantic.Field(alias="objectPropertyOptions"),
    ] = None
    text_property_options: typing_extensions.Annotated[
        typing.Optional[TextPropertyOptions],
        FieldMetadata(alias="textPropertyOptions"),
        pydantic.Field(alias="textPropertyOptions"),
    ] = None
    timestamp_property_options: typing_extensions.Annotated[
        typing.Optional[TimestampPropertyOptions],
        FieldMetadata(alias="timestampPropertyOptions"),
        pydantic.Field(alias="timestampPropertyOptions"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .object_property_options import ObjectPropertyOptions

update_forward_refs(PropertyDefinition, ObjectPropertyOptions=ObjectPropertyOptions)
