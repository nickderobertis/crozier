

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_base_consent_id import AeBaseConsentId
from .ae_consent_id import AeConsentId
from .ae_currency_request import AeCurrencyRequest
from .ae_service_initiation_authorization_detail_properties_personal_identifiable_information import (
    AeServiceInitiationAuthorizationDetailPropertiesPersonalIdentifiableInformation,
)
from .ae_service_initiation_consent_control_parameters import AeServiceInitiationConsentControlParameters
from .ae_service_initiation_consent_permission_codes import AeServiceInitiationConsentPermissionCodes
from .ae_service_initiation_creditor_reference import AeServiceInitiationCreditorReference
from .ae_service_initiation_debtor_reference import AeServiceInitiationDebtorReference
from .ae_service_initiation_payment_purpose_code import AeServiceInitiationPaymentPurposeCode
from .ae_service_initiation_sponsored_tpp_information import AeServiceInitiationSponsoredTppInformation
from .ar_consent_expiration_date_time import ArConsentExpirationDateTime
from .is_single_authorization import IsSingleAuthorization


class AeServiceInitiationAuthorizationDetailProperties(UniversalBaseModel):
    consent_id: typing_extensions.Annotated[
        AeConsentId, FieldMetadata(alias="ConsentId"), pydantic.Field(alias="ConsentId")
    ]
    base_consent_id: typing_extensions.Annotated[
        typing.Optional[AeBaseConsentId], FieldMetadata(alias="BaseConsentId"), pydantic.Field(alias="BaseConsentId")
    ] = None
    is_single_authorization: typing_extensions.Annotated[
        typing.Optional[IsSingleAuthorization],
        FieldMetadata(alias="IsSingleAuthorization"),
        pydantic.Field(alias="IsSingleAuthorization"),
    ] = None
    authorization_expiration_date_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="AuthorizationExpirationDateTime"),
        pydantic.Field(
            alias="AuthorizationExpirationDateTime",
            description="A time by which a Consent (in AwaitingAuthorization status) must be Authorized by the User.\nThe time window starts from the actual CreationDateTime (when the Consent is staged with the LFI).\nIf the current time window exceeds the Authorization Expiration Time Window (and the Consent status is AwaitingAuthorization) then the Consent Status must be set to Rejected.\nThe time window is based on a custom time format hhh:mm:ss. e.g. 720:00:00 represents a time window of 720 hours, 00 minutes, 00 seconds (30 days) after the CreationDateTime to Authorize the Consent.",
        ),
    ] = None
    """
    A time by which a Consent (in AwaitingAuthorization status) must be Authorized by the User.
    The time window starts from the actual CreationDateTime (when the Consent is staged with the LFI).
    If the current time window exceeds the Authorization Expiration Time Window (and the Consent status is AwaitingAuthorization) then the Consent Status must be set to Rejected.
    The time window is based on a custom time format hhh:mm:ss. e.g. 720:00:00 represents a time window of 720 hours, 00 minutes, 00 seconds (30 days) after the CreationDateTime to Authorize the Consent.
    """

    expiration_date_time: typing_extensions.Annotated[
        ArConsentExpirationDateTime,
        FieldMetadata(alias="ExpirationDateTime"),
        pydantic.Field(
            alias="ExpirationDateTime",
            description="Specified date and time the consent will expire.\n\nAll dates in the JSON payloads are represented in ISO 8601 date-time format.\nAll date-time fields in responses must include the timezone. An example is :2023-04-05T10:43:07+00:00",
        ),
    ]
    """
    Specified date and time the consent will expire.
    
    All dates in the JSON payloads are represented in ISO 8601 date-time format.
    All date-time fields in responses must include the timezone. An example is :2023-04-05T10:43:07+00:00
    """

    permissions: typing_extensions.Annotated[
        typing.Optional[typing.List[AeServiceInitiationConsentPermissionCodes]],
        FieldMetadata(alias="Permissions"),
        pydantic.Field(
            alias="Permissions",
            description="Specifies the permitted Account Access data types.\nThis is a list of the data groups being consented by the User, and requested for authorization with the LFI.\n\nThis allows a TPP to request a balance check permission.",
        ),
    ] = None
    """
    Specifies the permitted Account Access data types.
    This is a list of the data groups being consented by the User, and requested for authorization with the LFI.
    
    This allows a TPP to request a balance check permission.
    """

    currency_request: typing_extensions.Annotated[
        typing.Optional[AeCurrencyRequest],
        FieldMetadata(alias="CurrencyRequest"),
        pydantic.Field(alias="CurrencyRequest"),
    ] = None
    personal_identifiable_information: typing_extensions.Annotated[
        AeServiceInitiationAuthorizationDetailPropertiesPersonalIdentifiableInformation,
        FieldMetadata(alias="PersonalIdentifiableInformation"),
        pydantic.Field(
            alias="PersonalIdentifiableInformation",
            description="Personal Identifiable Information, represented in both encoded and decoded form using a `oneOf`, to help implementers readily understand both the structure and serialized form of the property.\n**Implementations MUST reflect the AEJWEPaymentPII Schema Object** **structure and the notes provided on implementing a JWS and JWE** **The decoded form AEPaymentPII is for guidance on content only**",
        ),
    ]
    """
    Personal Identifiable Information, represented in both encoded and decoded form using a `oneOf`, to help implementers readily understand both the structure and serialized form of the property.
    **Implementations MUST reflect the AEJWEPaymentPII Schema Object** **structure and the notes provided on implementing a JWS and JWE** **The decoded form AEPaymentPII is for guidance on content only**
    """

    control_parameters: typing_extensions.Annotated[
        AeServiceInitiationConsentControlParameters,
        FieldMetadata(alias="ControlParameters"),
        pydantic.Field(alias="ControlParameters"),
    ]
    debtor_reference: typing_extensions.Annotated[
        typing.Optional[AeServiceInitiationDebtorReference],
        FieldMetadata(alias="DebtorReference"),
        pydantic.Field(alias="DebtorReference"),
    ] = None
    creditor_reference: typing_extensions.Annotated[
        typing.Optional[AeServiceInitiationCreditorReference],
        FieldMetadata(alias="CreditorReference"),
        pydantic.Field(alias="CreditorReference"),
    ] = None
    payment_purpose_code: typing_extensions.Annotated[
        AeServiceInitiationPaymentPurposeCode,
        FieldMetadata(alias="PaymentPurposeCode"),
        pydantic.Field(alias="PaymentPurposeCode"),
    ]
    sponsored_tpp_information: typing_extensions.Annotated[
        typing.Optional[AeServiceInitiationSponsoredTppInformation],
        FieldMetadata(alias="SponsoredTPPInformation"),
        pydantic.Field(alias="SponsoredTPPInformation"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
