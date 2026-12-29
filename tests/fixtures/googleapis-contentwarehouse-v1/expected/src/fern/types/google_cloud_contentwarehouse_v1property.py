

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .google_cloud_contentwarehouse_v1date_time_array import GoogleCloudContentwarehouseV1DateTimeArray
from .google_cloud_contentwarehouse_v1enum_array import GoogleCloudContentwarehouseV1EnumArray
from .google_cloud_contentwarehouse_v1float_array import GoogleCloudContentwarehouseV1FloatArray
from .google_cloud_contentwarehouse_v1integer_array import GoogleCloudContentwarehouseV1IntegerArray
from .google_cloud_contentwarehouse_v1map_property import GoogleCloudContentwarehouseV1MapProperty
from .google_cloud_contentwarehouse_v1text_array import GoogleCloudContentwarehouseV1TextArray
from .google_cloud_contentwarehouse_v1timestamp_array import GoogleCloudContentwarehouseV1TimestampArray


class GoogleCloudContentwarehouseV1Property(UniversalBaseModel):
    """
    Property of a document.
    """

    date_time_values: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1DateTimeArray],
        FieldMetadata(alias="dateTimeValues"),
        pydantic.Field(
            alias="dateTimeValues",
            description="Date time property values. It is not supported by CMEK compliant deployment.",
        ),
    ] = None
    """
    Date time property values. It is not supported by CMEK compliant deployment.
    """

    enum_values: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1EnumArray],
        FieldMetadata(alias="enumValues"),
        pydantic.Field(alias="enumValues", description="Enum property values."),
    ] = None
    """
    Enum property values.
    """

    float_values: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1FloatArray],
        FieldMetadata(alias="floatValues"),
        pydantic.Field(alias="floatValues", description="Float property values."),
    ] = None
    """
    Float property values.
    """

    integer_values: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1IntegerArray],
        FieldMetadata(alias="integerValues"),
        pydantic.Field(alias="integerValues", description="Integer property values."),
    ] = None
    """
    Integer property values.
    """

    map_property: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1MapProperty],
        FieldMetadata(alias="mapProperty"),
        pydantic.Field(alias="mapProperty", description="Map property values."),
    ] = None
    """
    Map property values.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Required. Must match the name of a PropertyDefinition in the DocumentSchema.
    """

    property_values: typing_extensions.Annotated[
        typing.Optional["GoogleCloudContentwarehouseV1PropertyArray"],
        FieldMetadata(alias="propertyValues"),
        pydantic.Field(alias="propertyValues", description="Nested structured data property values."),
    ] = None
    """
    Nested structured data property values.
    """

    text_values: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1TextArray],
        FieldMetadata(alias="textValues"),
        pydantic.Field(alias="textValues", description="String/text property values."),
    ] = None
    """
    String/text property values.
    """

    timestamp_values: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1TimestampArray],
        FieldMetadata(alias="timestampValues"),
        pydantic.Field(
            alias="timestampValues",
            description="Timestamp property values. It is not supported by CMEK compliant deployment.",
        ),
    ] = None
    """
    Timestamp property values. It is not supported by CMEK compliant deployment.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .google_cloud_contentwarehouse_v1property_array import GoogleCloudContentwarehouseV1PropertyArray

update_forward_refs(
    GoogleCloudContentwarehouseV1Property,
    GoogleCloudContentwarehouseV1PropertyArray=GoogleCloudContentwarehouseV1PropertyArray,
)
