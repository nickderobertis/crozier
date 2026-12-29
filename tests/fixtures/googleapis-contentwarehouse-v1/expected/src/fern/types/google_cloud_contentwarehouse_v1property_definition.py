

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .google_cloud_contentwarehouse_v1date_time_type_options import GoogleCloudContentwarehouseV1DateTimeTypeOptions
from .google_cloud_contentwarehouse_v1enum_type_options import GoogleCloudContentwarehouseV1EnumTypeOptions
from .google_cloud_contentwarehouse_v1float_type_options import GoogleCloudContentwarehouseV1FloatTypeOptions
from .google_cloud_contentwarehouse_v1integer_type_options import GoogleCloudContentwarehouseV1IntegerTypeOptions
from .google_cloud_contentwarehouse_v1map_type_options import GoogleCloudContentwarehouseV1MapTypeOptions
from .google_cloud_contentwarehouse_v1property_definition_retrieval_importance import (
    GoogleCloudContentwarehouseV1PropertyDefinitionRetrievalImportance,
)
from .google_cloud_contentwarehouse_v1property_definition_schema_source import (
    GoogleCloudContentwarehouseV1PropertyDefinitionSchemaSource,
)
from .google_cloud_contentwarehouse_v1text_type_options import GoogleCloudContentwarehouseV1TextTypeOptions
from .google_cloud_contentwarehouse_v1timestamp_type_options import GoogleCloudContentwarehouseV1TimestampTypeOptions


class GoogleCloudContentwarehouseV1PropertyDefinition(UniversalBaseModel):
    """
    Defines the metadata for a schema property.
    """

    date_time_type_options: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1DateTimeTypeOptions],
        FieldMetadata(alias="dateTimeTypeOptions"),
        pydantic.Field(
            alias="dateTimeTypeOptions",
            description="Date time property. It is not supported by CMEK compliant deployment.",
        ),
    ] = None
    """
    Date time property. It is not supported by CMEK compliant deployment.
    """

    display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayName"),
        pydantic.Field(alias="displayName", description="The display-name for the property, used for front-end."),
    ] = None
    """
    The display-name for the property, used for front-end.
    """

    enum_type_options: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1EnumTypeOptions],
        FieldMetadata(alias="enumTypeOptions"),
        pydantic.Field(alias="enumTypeOptions", description="Enum/categorical property."),
    ] = None
    """
    Enum/categorical property.
    """

    float_type_options: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1FloatTypeOptions],
        FieldMetadata(alias="floatTypeOptions"),
        pydantic.Field(alias="floatTypeOptions", description="Float property."),
    ] = None
    """
    Float property.
    """

    integer_type_options: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1IntegerTypeOptions],
        FieldMetadata(alias="integerTypeOptions"),
        pydantic.Field(alias="integerTypeOptions", description="Integer property."),
    ] = None
    """
    Integer property.
    """

    is_filterable: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isFilterable"),
        pydantic.Field(
            alias="isFilterable",
            description="Whether the property can be filtered. If this is a sub-property, all the parent properties must be marked filterable.",
        ),
    ] = None
    """
    Whether the property can be filtered. If this is a sub-property, all the parent properties must be marked filterable.
    """

    is_metadata: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isMetadata"),
        pydantic.Field(
            alias="isMetadata",
            description="Whether the property is user supplied metadata. This out-of-the box placeholder setting can be used to tag derived properties. Its value and interpretation logic should be implemented by API user.",
        ),
    ] = None
    """
    Whether the property is user supplied metadata. This out-of-the box placeholder setting can be used to tag derived properties. Its value and interpretation logic should be implemented by API user.
    """

    is_repeatable: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isRepeatable"),
        pydantic.Field(alias="isRepeatable", description="Whether the property can have multiple values."),
    ] = None
    """
    Whether the property can have multiple values.
    """

    is_required: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isRequired"),
        pydantic.Field(
            alias="isRequired",
            description="Whether the property is mandatory. Default is 'false', i.e. populating property value can be skipped. If 'true' then user must populate the value for this property.",
        ),
    ] = None
    """
    Whether the property is mandatory. Default is 'false', i.e. populating property value can be skipped. If 'true' then user must populate the value for this property.
    """

    is_searchable: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isSearchable"),
        pydantic.Field(
            alias="isSearchable", description="Indicates that the property should be included in a global search."
        ),
    ] = None
    """
    Indicates that the property should be included in a global search.
    """

    map_type_options: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1MapTypeOptions],
        FieldMetadata(alias="mapTypeOptions"),
        pydantic.Field(alias="mapTypeOptions", description="Map property."),
    ] = None
    """
    Map property.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Required. The name of the metadata property. Must be unique within a document schema and is case insensitive. Names must be non-blank, start with a letter, and can contain alphanumeric characters and: /, :, -, _, and .
    """

    property_type_options: typing_extensions.Annotated[
        typing.Optional["GoogleCloudContentwarehouseV1PropertyTypeOptions"],
        FieldMetadata(alias="propertyTypeOptions"),
        pydantic.Field(alias="propertyTypeOptions", description="Nested structured data property."),
    ] = None
    """
    Nested structured data property.
    """

    retrieval_importance: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1PropertyDefinitionRetrievalImportance],
        FieldMetadata(alias="retrievalImportance"),
        pydantic.Field(
            alias="retrievalImportance", description="The retrieval importance of the property during search."
        ),
    ] = None
    """
    The retrieval importance of the property during search.
    """

    schema_sources: typing_extensions.Annotated[
        typing.Optional[typing.List[GoogleCloudContentwarehouseV1PropertyDefinitionSchemaSource]],
        FieldMetadata(alias="schemaSources"),
        pydantic.Field(
            alias="schemaSources", description="The mapping information between this property to another schema source."
        ),
    ] = None
    """
    The mapping information between this property to another schema source.
    """

    text_type_options: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1TextTypeOptions],
        FieldMetadata(alias="textTypeOptions"),
        pydantic.Field(alias="textTypeOptions", description="Text/string property."),
    ] = None
    """
    Text/string property.
    """

    timestamp_type_options: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1TimestampTypeOptions],
        FieldMetadata(alias="timestampTypeOptions"),
        pydantic.Field(
            alias="timestampTypeOptions",
            description="Timestamp property. It is not supported by CMEK compliant deployment.",
        ),
    ] = None
    """
    Timestamp property. It is not supported by CMEK compliant deployment.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .google_cloud_contentwarehouse_v1property_type_options import GoogleCloudContentwarehouseV1PropertyTypeOptions

update_forward_refs(
    GoogleCloudContentwarehouseV1PropertyDefinition,
    GoogleCloudContentwarehouseV1PropertyTypeOptions=GoogleCloudContentwarehouseV1PropertyTypeOptions,
)
