

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_feature_property_id_proto_field_type import GeostoreFeaturePropertyIdProtoFieldType


class GeostoreFeaturePropertyIdProto(UniversalBaseModel):
    """
    Message to represent a "feature property" as an abstract construct. Most feature properties are mapped one to one with the EditProto field types. However in some cases the EditProto field type granularity is too coarse to support use-cases that rely on feature properties (such as per-value rights tracking). When that is the case, the feature property is augmented with a secondary field.
    """

    attachment_type_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="attachmentTypeId"),
        pydantic.Field(alias="attachmentTypeId", description="Required when field_type == ATTACHMENT."),
    ] = None
    """
    Required when field_type == ATTACHMENT.
    """

    attribute_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="attributeId"),
        pydantic.Field(alias="attributeId", description="Required when field_type == FEATURE_ATTRIBUTE."),
    ] = None
    """
    Required when field_type == FEATURE_ATTRIBUTE.
    """

    field_type: typing_extensions.Annotated[
        typing.Optional[GeostoreFeaturePropertyIdProtoFieldType],
        FieldMetadata(alias="fieldType"),
        pydantic.Field(alias="fieldType"),
    ] = None
    kg_property_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="kgPropertyId"),
        pydantic.Field(alias="kgPropertyId", description="Required when field_type == KNOWLEDGE_GRAPH_PROPERTY."),
    ] = None
    """
    Required when field_type == KNOWLEDGE_GRAPH_PROPERTY.
    """

    name_language: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="nameLanguage"),
        pydantic.Field(alias="nameLanguage", description="RESERVED"),
    ] = None
    """
    RESERVED
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
