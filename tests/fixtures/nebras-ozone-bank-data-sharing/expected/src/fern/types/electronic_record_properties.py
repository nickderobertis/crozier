

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .electronic_record_properties_calendar_type import ElectronicRecordPropertiesCalendarType
from .electronic_record_properties_type import ElectronicRecordPropertiesType
from .electronic_record_source_properties import ElectronicRecordSourceProperties
from .iso_date_time import IsoDateTime


class ElectronicRecordProperties(UniversalBaseModel):
    """
    Representing the record used to perform the identity verification.
    """

    type: ElectronicRecordPropertiesType = pydantic.Field()
    """
    String denoting the type of electronic record
    """

    personal_number: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="personalNumber"),
        pydantic.Field(
            alias="personalNumber",
            description="String representing an identifier that is assigned to the customer and is not limited to being used in one record, for example a national identification number, personal identity number, citizen number, social security number, driver number, account number, customer number, licensee number, etc.",
        ),
    ]
    """
    String representing an identifier that is assigned to the customer and is not limited to being used in one record, for example a national identification number, personal identity number, citizen number, social security number, driver number, account number, customer number, licensee number, etc.
    """

    calendar_type: typing_extensions.Annotated[
        ElectronicRecordPropertiesCalendarType,
        FieldMetadata(alias="calendarType"),
        pydantic.Field(
            alias="calendarType",
            description='The type of calendar used for the date of issuance and date of expiry in the document evidence\nAllowable values:\n"Islamic Calendar"\n"Gregorian Calendar"\nBoth calendars must follow YYYY-MM-DD',
        ),
    ]
    """
    The type of calendar used for the date of issuance and date of expiry in the document evidence
    Allowable values:
    "Islamic Calendar"
    "Gregorian Calendar"
    Both calendars must follow YYYY-MM-DD
    """

    created_at: typing_extensions.Annotated[
        IsoDateTime, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ]
    date_of_expiry: typing_extensions.Annotated[
        IsoDateTime, FieldMetadata(alias="dateOfExpiry"), pydantic.Field(alias="dateOfExpiry")
    ]
    source: ElectronicRecordSourceProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
