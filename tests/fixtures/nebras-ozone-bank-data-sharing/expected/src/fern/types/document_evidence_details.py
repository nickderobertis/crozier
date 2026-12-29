

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .document_evidence_details_calendar_type import DocumentEvidenceDetailsCalendarType
from .document_evidence_details_issuer import DocumentEvidenceDetailsIssuer
from .document_evidence_details_type import DocumentEvidenceDetailsType
from .iso_date_time import IsoDateTime


class DocumentEvidenceDetails(UniversalBaseModel):
    """
    Representing the document used to perform the identity verification.
    """

    type: typing.Optional[DocumentEvidenceDetailsType] = pydantic.Field(default=None)
    """
    The type of document used for evidence checking
    """

    document_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="documentNumber"),
        pydantic.Field(
            alias="documentNumber", description="The unique id number in the evidence used for verification checking"
        ),
    ] = None
    """
    The unique id number in the evidence used for verification checking
    """

    personal_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="personalNumber"),
        pydantic.Field(
            alias="personalNumber",
            description="An identifier that is assigned to the End-User and is not limited to being used in one document, for example a national identification number, personal identity number, citizen number, social security number, driver number, account number, customer number, licensee number, etc",
        ),
    ] = None
    """
    An identifier that is assigned to the End-User and is not limited to being used in one document, for example a national identification number, personal identity number, citizen number, social security number, driver number, account number, customer number, licensee number, etc
    """

    serial_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="serialNumber"),
        pydantic.Field(
            alias="serialNumber",
            description="An identifier/number that identifies the document irrespective of any personalization information (this usually only applies to physical artifacts and is present before personalization).",
        ),
    ] = None
    """
    An identifier/number that identifies the document irrespective of any personalization information (this usually only applies to physical artifacts and is present before personalization).
    """

    calendar_type: typing_extensions.Annotated[
        typing.Optional[DocumentEvidenceDetailsCalendarType],
        FieldMetadata(alias="calendarType"),
        pydantic.Field(
            alias="calendarType",
            description='The type of calendar used for the date of issuance and date of expiry in the document evidence\nAllowable values:\n"Islamic Calendar"\n"Gregorian Calendar"\nBoth calendars must follow YYYY-MM-DD',
        ),
    ] = None
    """
    The type of calendar used for the date of issuance and date of expiry in the document evidence
    Allowable values:
    "Islamic Calendar"
    "Gregorian Calendar"
    Both calendars must follow YYYY-MM-DD
    """

    date_of_issuance: typing_extensions.Annotated[
        typing.Optional[IsoDateTime], FieldMetadata(alias="dateOfIssuance"), pydantic.Field(alias="dateOfIssuance")
    ] = None
    date_of_expiry: typing_extensions.Annotated[
        typing.Optional[IsoDateTime], FieldMetadata(alias="dateOfExpiry"), pydantic.Field(alias="dateOfExpiry")
    ] = None
    issuer: typing.Optional[DocumentEvidenceDetailsIssuer] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
