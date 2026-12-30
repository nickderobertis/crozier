

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_attribute_id_proto import GeostoreAttributeIdProto
from .geostore_attribute_proto_value_type import GeostoreAttributeProtoValueType
from .geostore_attribute_value_display_proto import GeostoreAttributeValueDisplayProto
from .geostore_field_metadata_proto import GeostoreFieldMetadataProto
from .proto2bridge_message_set import Proto2BridgeMessageSet


class GeostoreAttributeProto(UniversalBaseModel):
    """
    Protocol buffer for attaching attributes and values to instances. This is for assigning a particular attribute and value to a repository item, not for metadata. For protocol buffers that represents metadata about attributes and values, see CanonicalAttribute in itemclass.proto and ValueSpace in valuespace.proto.
    """

    application_data: typing_extensions.Annotated[
        typing.Optional[Proto2BridgeMessageSet],
        FieldMetadata(alias="applicationData"),
        pydantic.Field(alias="applicationData"),
    ] = None
    attribute_display: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreAttributeValueDisplayProto]],
        FieldMetadata(alias="attributeDisplay"),
        pydantic.Field(alias="attributeDisplay"),
    ] = None
    boolean_value: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="booleanValue"), pydantic.Field(alias="booleanValue")
    ] = None
    canonical_attribute_id: typing_extensions.Annotated[
        typing.Optional[GeostoreAttributeIdProto],
        FieldMetadata(alias="canonicalAttributeId"),
        pydantic.Field(
            alias="canonicalAttributeId", description="The canonical attribute for this attribute instance."
        ),
    ] = None
    """
    The canonical attribute for this attribute instance.
    """

    double_value: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="doubleValue"), pydantic.Field(alias="doubleValue")
    ] = None
    enum_id_value: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="enumIdValue"),
        pydantic.Field(
            alias="enumIdValue",
            description='For those attribute ids that expect their values to be taken from an enumeration-style set of values, that value\'s gcid should be stored here, e.g. "gcid:attval_yes".',
        ),
    ] = None
    """
    For those attribute ids that expect their values to be taken from an enumeration-style set of values, that value's gcid should be stored here, e.g. "gcid:attval_yes".
    """

    float_value: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="floatValue"), pydantic.Field(alias="floatValue")
    ] = None
    int64value: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="int64Value"), pydantic.Field(alias="int64Value")
    ] = None
    integer_value: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="integerValue"), pydantic.Field(alias="integerValue")
    ] = None
    item_class_id: typing_extensions.Annotated[
        typing.Optional[GeostoreAttributeIdProto],
        FieldMetadata(alias="itemClassId"),
        pydantic.Field(alias="itemClassId"),
    ] = None
    metadata: typing.Optional[GeostoreFieldMetadataProto] = pydantic.Field(default=None)
    """
    Field-level metadata for this attribute
    """

    proto_value: typing_extensions.Annotated[
        typing.Optional[Proto2BridgeMessageSet],
        FieldMetadata(alias="protoValue"),
        pydantic.Field(
            alias="protoValue",
            description="Fully qualified package name because genprotohdf uses genproto for this proto2 syntax: https://wiki.corp.google.com/twiki/bin/view/Main/Proto2WithGenproto",
        ),
    ] = None
    """
    Fully qualified package name because genprotohdf uses genproto for this proto2 syntax: https://wiki.corp.google.com/twiki/bin/view/Main/Proto2WithGenproto
    """

    string_value: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="stringValue"),
        pydantic.Field(
            alias="stringValue", description="The attribute value falls into one of these fields, based on value_type:"
        ),
    ] = None
    """
    The attribute value falls into one of these fields, based on value_type:
    """

    uint32value: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="uint32Value"), pydantic.Field(alias="uint32Value")
    ] = None
    value_display: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreAttributeValueDisplayProto]],
        FieldMetadata(alias="valueDisplay"),
        pydantic.Field(
            alias="valueDisplay",
            description="Used to store language-specific names of this attribute's value (e.g. a translation into another language).",
        ),
    ] = None
    """
    Used to store language-specific names of this attribute's value (e.g. a translation into another language).
    """

    value_space_id: typing_extensions.Annotated[
        typing.Optional[GeostoreAttributeIdProto],
        FieldMetadata(alias="valueSpaceId"),
        pydantic.Field(alias="valueSpaceId"),
    ] = None
    value_type: typing_extensions.Annotated[
        typing.Optional[GeostoreAttributeProtoValueType],
        FieldMetadata(alias="valueType"),
        pydantic.Field(alias="valueType"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
