

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_type_date import GoogleTypeDate
from .google_type_date_time import GoogleTypeDateTime
from .google_type_money import GoogleTypeMoney
from .google_type_postal_address import GoogleTypePostalAddress


class GoogleCloudDocumentaiV1DocumentEntityNormalizedValue(UniversalBaseModel):
    """
    Parsed and normalized entity value.
    """

    address_value: typing_extensions.Annotated[
        typing.Optional[GoogleTypePostalAddress],
        FieldMetadata(alias="addressValue"),
        pydantic.Field(
            alias="addressValue",
            description="Postal address. See also: https://github.com/googleapis/googleapis/blob/master/google/type/postal_address.proto",
        ),
    ] = None
    """
    Postal address. See also: https://github.com/googleapis/googleapis/blob/master/google/type/postal_address.proto
    """

    boolean_value: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="booleanValue"),
        pydantic.Field(
            alias="booleanValue",
            description="Boolean value. Can be used for entities with binary values, or for checkboxes.",
        ),
    ] = None
    """
    Boolean value. Can be used for entities with binary values, or for checkboxes.
    """

    date_value: typing_extensions.Annotated[
        typing.Optional[GoogleTypeDate],
        FieldMetadata(alias="dateValue"),
        pydantic.Field(
            alias="dateValue",
            description="Date value. Includes year, month, day. See also: https://github.com/googleapis/googleapis/blob/master/google/type/date.proto",
        ),
    ] = None
    """
    Date value. Includes year, month, day. See also: https://github.com/googleapis/googleapis/blob/master/google/type/date.proto
    """

    datetime_value: typing_extensions.Annotated[
        typing.Optional[GoogleTypeDateTime],
        FieldMetadata(alias="datetimeValue"),
        pydantic.Field(
            alias="datetimeValue",
            description="DateTime value. Includes date, time, and timezone. See also: https://github.com/googleapis/googleapis/blob/master/google/type/datetime.proto",
        ),
    ] = None
    """
    DateTime value. Includes date, time, and timezone. See also: https://github.com/googleapis/googleapis/blob/master/google/type/datetime.proto
    """

    float_value: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="floatValue"),
        pydantic.Field(alias="floatValue", description="Float value."),
    ] = None
    """
    Float value.
    """

    integer_value: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="integerValue"),
        pydantic.Field(alias="integerValue", description="Integer value."),
    ] = None
    """
    Integer value.
    """

    money_value: typing_extensions.Annotated[
        typing.Optional[GoogleTypeMoney],
        FieldMetadata(alias="moneyValue"),
        pydantic.Field(
            alias="moneyValue",
            description="Money value. See also: https://github.com/googleapis/googleapis/blob/master/google/type/money.proto",
        ),
    ] = None
    """
    Money value. See also: https://github.com/googleapis/googleapis/blob/master/google/type/money.proto
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional. An optional field to store a normalized string. For some entity types, one of respective `structured_value` fields may also be populated. Also not all the types of `structured_value` will be normalized. For example, some processors may not generate `float` or `integer` normalized text by default. Below are sample formats mapped to structured values. - Money/Currency type (`money_value`) is in the ISO 4217 text format. - Date type (`date_value`) is in the ISO 8601 text format. - Datetime type (`datetime_value`) is in the ISO 8601 text format.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
