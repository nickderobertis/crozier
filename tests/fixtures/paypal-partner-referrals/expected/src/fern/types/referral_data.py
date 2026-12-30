

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .account import Account
from .capabilities_list import CapabilitiesList
from .country_code import CountryCode
from .dependent_process_list import DependentProcessList
from .email_address import EmailAddress
from .financial_instruments import FinancialInstruments
from .language import Language
from .legal_consent_list import LegalConsentList
from .operation_list import OperationList
from .partner_config_override import PartnerConfigOverride
from .payout_attributes import PayoutAttributes
from .product_list import ProductList


class ReferralData(Account):
    """
    The customer's referral data that partners share with PayPal.
    """

    email: typing.Optional[EmailAddress] = pydantic.Field(default=None)
    """
    Email address of the customer used to create the account.
    """

    preferred_language_code: typing.Optional[Language] = pydantic.Field(default=None)
    """
    The preferred [locale code](/docs/api/reference/locale-codes/) to use in the onboarding flow for the customer.
    """

    tracking_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The partner's unique identifier for this customer in their system which can be used to track user in PayPal.
    """

    partner_config_override: typing.Optional[PartnerConfigOverride] = pydantic.Field(default=None)
    """
    The configuration property that the partner intends to override for this onboarding request.
    """

    financial_instruments: typing.Optional[FinancialInstruments] = pydantic.Field(default=None)
    """
    Array of financial instruments attached to the customer's account.
    """

    operations: OperationList
    products: typing.Optional[ProductList] = None
    capabilities: typing.Optional[CapabilitiesList] = None
    outside_process_dependencies: typing.Optional[DependentProcessList] = None
    legal_consents: LegalConsentList
    payout_attributes: typing.Optional[PayoutAttributes] = pydantic.Field(default=None)
    """
    Payout specific attributes.
    """

    legal_country_code: typing.Optional[CountryCode] = pydantic.Field(default=None)
    """
    Legal Country Code.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
