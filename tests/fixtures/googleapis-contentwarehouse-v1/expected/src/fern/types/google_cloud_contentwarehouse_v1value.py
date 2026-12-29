

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_contentwarehouse_v1enum_value import GoogleCloudContentwarehouseV1EnumValue
from .google_cloud_contentwarehouse_v1timestamp_value import GoogleCloudContentwarehouseV1TimestampValue
from .google_type_date_time import GoogleTypeDateTime


class GoogleCloudContentwarehouseV1Value(UniversalBaseModel):
    """
    `Value` represents a dynamically typed value which can be either be a float, a integer, a string, or a datetime value. A producer of value is expected to set one of these variants. Absence of any variant indicates an error.
    """

    boolean_value: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="booleanValue"),
        pydantic.Field(alias="booleanValue", description="Represents a boolean value."),
    ] = None
    """
    Represents a boolean value.
    """

    datetime_value: typing_extensions.Annotated[
        typing.Optional[GoogleTypeDateTime],
        FieldMetadata(alias="datetimeValue"),
        pydantic.Field(alias="datetimeValue", description="Represents a datetime value."),
    ] = None
    """
    Represents a datetime value.
    """

    enum_value: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1EnumValue],
        FieldMetadata(alias="enumValue"),
        pydantic.Field(alias="enumValue", description="Represents an enum value."),
    ] = None
    """
    Represents an enum value.
    """

    float_value: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="floatValue"),
        pydantic.Field(alias="floatValue", description="Represents a float value."),
    ] = None
    """
    Represents a float value.
    """

    int_value: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="intValue"),
        pydantic.Field(alias="intValue", description="Represents a integer value."),
    ] = None
    """
    Represents a integer value.
    """

    string_value: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="stringValue"),
        pydantic.Field(alias="stringValue", description="Represents a string value."),
    ] = None
    """
    Represents a string value.
    """

    timestamp_value: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1TimestampValue],
        FieldMetadata(alias="timestampValue"),
        pydantic.Field(alias="timestampValue", description="Represents a timestamp value."),
    ] = None
    """
    Represents a timestamp value.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
