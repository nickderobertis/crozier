

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_accepted_authorization_type import AeAcceptedAuthorizationType
from .ae_authorization_expiration_date_time import AeAuthorizationExpirationDateTime
from .ae_base_consent_id import AeBaseConsentId
from .ae_charges import AeCharges
from .ae_consent_expiration_date_time import AeConsentExpirationDateTime
from .ae_consent_id import AeConsentId
from .ae_consent_permissions import AeConsentPermissions
from .ae_consent_status import AeConsentStatus
from .ae_creation_date_time import AeCreationDateTime
from .ae_currency_request import AeCurrencyRequest
from .ae_exchange_rate_information import AeExchangeRateInformation
from .ae_payment_consumption import AePaymentConsumption
from .ae_payment_purpose_code import AePaymentPurposeCode
from .ae_revoked_by import AeRevokedBy
from .ae_service_initiation_consent_control_parameters import AeServiceInitiationConsentControlParameters
from .ae_service_initiation_creditor_reference import AeServiceInitiationCreditorReference
from .ae_service_initiation_debtor_reference import AeServiceInitiationDebtorReference
from .ae_service_initiation_open_finance_billing import AeServiceInitiationOpenFinanceBilling
from .ae_sponsored_tpp_information import AeSponsoredTppInformation
from .ae_status_update_date_time import AeStatusUpdateDateTime


class AePaymentConsentResponseData(UniversalBaseModel):
    consent_id: typing_extensions.Annotated[
        AeConsentId, FieldMetadata(alias="ConsentId"), pydantic.Field(alias="ConsentId")
    ]
    base_consent_id: typing_extensions.Annotated[
        typing.Optional[AeBaseConsentId], FieldMetadata(alias="BaseConsentId"), pydantic.Field(alias="BaseConsentId")
    ] = None
    is_single_authorization: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="IsSingleAuthorization"),
        pydantic.Field(
            alias="IsSingleAuthorization",
            description="Specifies to the LFI that the consent authorization must be completed in a single authorization Step\nwith the LFI",
        ),
    ] = None
    """
    Specifies to the LFI that the consent authorization must be completed in a single authorization Step
    with the LFI
    """

    authorization_expiration_date_time: typing_extensions.Annotated[
        typing.Optional[AeAuthorizationExpirationDateTime],
        FieldMetadata(alias="AuthorizationExpirationDateTime"),
        pydantic.Field(alias="AuthorizationExpirationDateTime"),
    ] = None
    permissions: typing_extensions.Annotated[
        typing.Optional[AeConsentPermissions], FieldMetadata(alias="Permissions"), pydantic.Field(alias="Permissions")
    ] = None
    accepted_authorization_type: typing_extensions.Annotated[
        typing.Optional[AeAcceptedAuthorizationType],
        FieldMetadata(alias="AcceptedAuthorizationType"),
        pydantic.Field(alias="AcceptedAuthorizationType"),
    ] = None
    expiration_date_time: typing_extensions.Annotated[
        AeConsentExpirationDateTime,
        FieldMetadata(alias="ExpirationDateTime"),
        pydantic.Field(alias="ExpirationDateTime"),
    ]
    status: typing_extensions.Annotated[AeConsentStatus, FieldMetadata(alias="Status"), pydantic.Field(alias="Status")]
    revoked_by: typing_extensions.Annotated[
        typing.Optional[AeRevokedBy], FieldMetadata(alias="RevokedBy"), pydantic.Field(alias="RevokedBy")
    ] = None
    creation_date_time: typing_extensions.Annotated[
        typing.Optional[AeCreationDateTime],
        FieldMetadata(alias="CreationDateTime"),
        pydantic.Field(alias="CreationDateTime"),
    ] = None
    status_update_date_time: typing_extensions.Annotated[
        typing.Optional[AeStatusUpdateDateTime],
        FieldMetadata(alias="StatusUpdateDateTime"),
        pydantic.Field(alias="StatusUpdateDateTime"),
    ] = None
    charges: typing_extensions.Annotated[
        typing.Optional[AeCharges], FieldMetadata(alias="Charges"), pydantic.Field(alias="Charges")
    ] = None
    exchange_rate: typing_extensions.Annotated[
        typing.Optional[AeExchangeRateInformation],
        FieldMetadata(alias="ExchangeRate"),
        pydantic.Field(alias="ExchangeRate"),
    ] = None
    currency_request: typing_extensions.Annotated[
        typing.Optional[AeCurrencyRequest],
        FieldMetadata(alias="CurrencyRequest"),
        pydantic.Field(alias="CurrencyRequest"),
    ] = None
    control_parameters: typing_extensions.Annotated[
        typing.Optional[AeServiceInitiationConsentControlParameters],
        FieldMetadata(alias="ControlParameters"),
        pydantic.Field(alias="ControlParameters"),
    ] = None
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
        typing.Optional[AePaymentPurposeCode],
        FieldMetadata(alias="PaymentPurposeCode"),
        pydantic.Field(alias="PaymentPurposeCode"),
    ] = None
    sponsored_tpp_information: typing_extensions.Annotated[
        typing.Optional[AeSponsoredTppInformation],
        FieldMetadata(alias="SponsoredTPPInformation"),
        pydantic.Field(alias="SponsoredTPPInformation"),
    ] = None
    payment_consumption: typing_extensions.Annotated[
        typing.Optional[AePaymentConsumption],
        FieldMetadata(alias="PaymentConsumption"),
        pydantic.Field(alias="PaymentConsumption"),
    ] = None
    open_finance_billing: typing_extensions.Annotated[
        typing.Optional[AeServiceInitiationOpenFinanceBilling],
        FieldMetadata(alias="OpenFinanceBilling"),
        pydantic.Field(alias="OpenFinanceBilling"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
