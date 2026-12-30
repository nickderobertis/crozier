



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .bad_request_error_body import BadRequestErrorBody
    from .card_missing_required_fields_error import CardMissingRequiredFieldsError
    from .card_missing_required_fields_error_embedded import CardMissingRequiredFieldsErrorEmbedded
    from .card_missing_required_fields_error_embedded_errors_item import (
        CardMissingRequiredFieldsErrorEmbeddedErrorsItem,
    )
    from .create_customer_bank_funding_source_with_account_numbers import (
        CreateCustomerBankFundingSourceWithAccountNumbers,
    )
    from .create_customer_bank_funding_source_with_account_numbers_bank_account_type import (
        CreateCustomerBankFundingSourceWithAccountNumbersBankAccountType,
    )
    from .create_customer_bank_funding_source_with_account_numbers_channels_item import (
        CreateCustomerBankFundingSourceWithAccountNumbersChannelsItem,
    )
    from .create_customer_bank_funding_source_with_account_numbers_links import (
        CreateCustomerBankFundingSourceWithAccountNumbersLinks,
    )
    from .create_customer_bank_funding_source_with_account_numbers_links_on_demand_authorization import (
        CreateCustomerBankFundingSourceWithAccountNumbersLinksOnDemandAuthorization,
    )
    from .create_customer_bank_funding_source_with_plaid import CreateCustomerBankFundingSourceWithPlaid
    from .create_customer_bank_funding_source_with_plaid_bank_account_type import (
        CreateCustomerBankFundingSourceWithPlaidBankAccountType,
    )
    from .create_customer_bank_funding_source_with_plaid_channels_item import (
        CreateCustomerBankFundingSourceWithPlaidChannelsItem,
    )
    from .create_customer_bank_funding_source_with_plaid_links import CreateCustomerBankFundingSourceWithPlaidLinks
    from .create_customer_bank_funding_source_with_plaid_links_on_demand_authorization import (
        CreateCustomerBankFundingSourceWithPlaidLinksOnDemandAuthorization,
    )
    from .create_customer_card_funding_source_with_exchange import CreateCustomerCardFundingSourceWithExchange
    from .create_customer_card_funding_source_with_exchange_card_details import (
        CreateCustomerCardFundingSourceWithExchangeCardDetails,
    )
    from .create_customer_card_funding_source_with_exchange_card_details_billing_address import (
        CreateCustomerCardFundingSourceWithExchangeCardDetailsBillingAddress,
    )
    from .create_customer_card_funding_source_with_exchange_links import (
        CreateCustomerCardFundingSourceWithExchangeLinks,
    )
    from .create_customer_card_funding_source_with_exchange_links_exchange import (
        CreateCustomerCardFundingSourceWithExchangeLinksExchange,
    )
    from .create_customer_exchange_funding_source import CreateCustomerExchangeFundingSource
    from .create_customer_exchange_funding_source_bank_account_type import (
        CreateCustomerExchangeFundingSourceBankAccountType,
    )
    from .create_customer_exchange_funding_source_links import CreateCustomerExchangeFundingSourceLinks
    from .create_customer_exchange_funding_source_links_exchange import CreateCustomerExchangeFundingSourceLinksExchange
    from .create_customer_exchange_funding_source_links_on_demand_authorization import (
        CreateCustomerExchangeFundingSourceLinksOnDemandAuthorization,
    )
    from .create_customer_funding_source import CreateCustomerFundingSource
    from .create_customer_virtual_account_funding_source import CreateCustomerVirtualAccountFundingSource
    from .create_customer_virtual_account_funding_source_bank_account_type import (
        CreateCustomerVirtualAccountFundingSourceBankAccountType,
    )
    from .create_customer_virtual_account_funding_source_type import CreateCustomerVirtualAccountFundingSourceType
    from .duplicate_funding_source_error import DuplicateFundingSourceError
    from .forbidden_error_body import ForbiddenErrorBody
    from .funding_source import FundingSource
    from .funding_source_bank_usage_type import FundingSourceBankUsageType
    from .funding_source_card_details import FundingSourceCardDetails
    from .funding_source_card_details_billing_address import FundingSourceCardDetailsBillingAddress
    from .funding_source_channels_item import FundingSourceChannelsItem
    from .funding_sources import FundingSources
    from .funding_sources_embedded import FundingSourcesEmbedded
    from .hal_link import HalLink
    from .inactive_exchange_error import InactiveExchangeError
    from .invalid_exchange_token_error import InvalidExchangeTokenError
    from .invalid_token_error_body import InvalidTokenErrorBody
    from .invalid_token_error_body_embedded import InvalidTokenErrorBodyEmbedded
    from .invalid_token_error_body_embedded_errors_item import InvalidTokenErrorBodyEmbeddedErrorsItem
    from .maximum_cards_exceeded_error import MaximumCardsExceededError
    from .maximum_cards_exceeded_error_embedded import MaximumCardsExceededErrorEmbedded
    from .maximum_cards_exceeded_error_embedded_errors_item import MaximumCardsExceededErrorEmbeddedErrorsItem
    from .not_found_error_body import NotFoundErrorBody
    from .on_demand_authorization import OnDemandAuthorization
    from .on_demand_authorization_links import OnDemandAuthorizationLinks
    from .on_demand_authorization_links_self import OnDemandAuthorizationLinksSelf
    from .remove_bank import RemoveBank
    from .unsupported_card_country_error import UnsupportedCardCountryError
    from .unsupported_card_country_error_embedded import UnsupportedCardCountryErrorEmbedded
    from .unsupported_card_country_error_embedded_errors_item import UnsupportedCardCountryErrorEmbeddedErrorsItem
    from .update_unverified_bank import UpdateUnverifiedBank
    from .update_verified_bank import UpdateVerifiedBank
    from .verify_micro_deposits import VerifyMicroDeposits
    from .verify_micro_deposits_amount1 import VerifyMicroDepositsAmount1
    from .verify_micro_deposits_amount2 import VerifyMicroDepositsAmount2
_dynamic_imports: typing.Dict[str, str] = {
    "BadRequestErrorBody": ".bad_request_error_body",
    "CardMissingRequiredFieldsError": ".card_missing_required_fields_error",
    "CardMissingRequiredFieldsErrorEmbedded": ".card_missing_required_fields_error_embedded",
    "CardMissingRequiredFieldsErrorEmbeddedErrorsItem": ".card_missing_required_fields_error_embedded_errors_item",
    "CreateCustomerBankFundingSourceWithAccountNumbers": ".create_customer_bank_funding_source_with_account_numbers",
    "CreateCustomerBankFundingSourceWithAccountNumbersBankAccountType": ".create_customer_bank_funding_source_with_account_numbers_bank_account_type",
    "CreateCustomerBankFundingSourceWithAccountNumbersChannelsItem": ".create_customer_bank_funding_source_with_account_numbers_channels_item",
    "CreateCustomerBankFundingSourceWithAccountNumbersLinks": ".create_customer_bank_funding_source_with_account_numbers_links",
    "CreateCustomerBankFundingSourceWithAccountNumbersLinksOnDemandAuthorization": ".create_customer_bank_funding_source_with_account_numbers_links_on_demand_authorization",
    "CreateCustomerBankFundingSourceWithPlaid": ".create_customer_bank_funding_source_with_plaid",
    "CreateCustomerBankFundingSourceWithPlaidBankAccountType": ".create_customer_bank_funding_source_with_plaid_bank_account_type",
    "CreateCustomerBankFundingSourceWithPlaidChannelsItem": ".create_customer_bank_funding_source_with_plaid_channels_item",
    "CreateCustomerBankFundingSourceWithPlaidLinks": ".create_customer_bank_funding_source_with_plaid_links",
    "CreateCustomerBankFundingSourceWithPlaidLinksOnDemandAuthorization": ".create_customer_bank_funding_source_with_plaid_links_on_demand_authorization",
    "CreateCustomerCardFundingSourceWithExchange": ".create_customer_card_funding_source_with_exchange",
    "CreateCustomerCardFundingSourceWithExchangeCardDetails": ".create_customer_card_funding_source_with_exchange_card_details",
    "CreateCustomerCardFundingSourceWithExchangeCardDetailsBillingAddress": ".create_customer_card_funding_source_with_exchange_card_details_billing_address",
    "CreateCustomerCardFundingSourceWithExchangeLinks": ".create_customer_card_funding_source_with_exchange_links",
    "CreateCustomerCardFundingSourceWithExchangeLinksExchange": ".create_customer_card_funding_source_with_exchange_links_exchange",
    "CreateCustomerExchangeFundingSource": ".create_customer_exchange_funding_source",
    "CreateCustomerExchangeFundingSourceBankAccountType": ".create_customer_exchange_funding_source_bank_account_type",
    "CreateCustomerExchangeFundingSourceLinks": ".create_customer_exchange_funding_source_links",
    "CreateCustomerExchangeFundingSourceLinksExchange": ".create_customer_exchange_funding_source_links_exchange",
    "CreateCustomerExchangeFundingSourceLinksOnDemandAuthorization": ".create_customer_exchange_funding_source_links_on_demand_authorization",
    "CreateCustomerFundingSource": ".create_customer_funding_source",
    "CreateCustomerVirtualAccountFundingSource": ".create_customer_virtual_account_funding_source",
    "CreateCustomerVirtualAccountFundingSourceBankAccountType": ".create_customer_virtual_account_funding_source_bank_account_type",
    "CreateCustomerVirtualAccountFundingSourceType": ".create_customer_virtual_account_funding_source_type",
    "DuplicateFundingSourceError": ".duplicate_funding_source_error",
    "ForbiddenErrorBody": ".forbidden_error_body",
    "FundingSource": ".funding_source",
    "FundingSourceBankUsageType": ".funding_source_bank_usage_type",
    "FundingSourceCardDetails": ".funding_source_card_details",
    "FundingSourceCardDetailsBillingAddress": ".funding_source_card_details_billing_address",
    "FundingSourceChannelsItem": ".funding_source_channels_item",
    "FundingSources": ".funding_sources",
    "FundingSourcesEmbedded": ".funding_sources_embedded",
    "HalLink": ".hal_link",
    "InactiveExchangeError": ".inactive_exchange_error",
    "InvalidExchangeTokenError": ".invalid_exchange_token_error",
    "InvalidTokenErrorBody": ".invalid_token_error_body",
    "InvalidTokenErrorBodyEmbedded": ".invalid_token_error_body_embedded",
    "InvalidTokenErrorBodyEmbeddedErrorsItem": ".invalid_token_error_body_embedded_errors_item",
    "MaximumCardsExceededError": ".maximum_cards_exceeded_error",
    "MaximumCardsExceededErrorEmbedded": ".maximum_cards_exceeded_error_embedded",
    "MaximumCardsExceededErrorEmbeddedErrorsItem": ".maximum_cards_exceeded_error_embedded_errors_item",
    "NotFoundErrorBody": ".not_found_error_body",
    "OnDemandAuthorization": ".on_demand_authorization",
    "OnDemandAuthorizationLinks": ".on_demand_authorization_links",
    "OnDemandAuthorizationLinksSelf": ".on_demand_authorization_links_self",
    "RemoveBank": ".remove_bank",
    "UnsupportedCardCountryError": ".unsupported_card_country_error",
    "UnsupportedCardCountryErrorEmbedded": ".unsupported_card_country_error_embedded",
    "UnsupportedCardCountryErrorEmbeddedErrorsItem": ".unsupported_card_country_error_embedded_errors_item",
    "UpdateUnverifiedBank": ".update_unverified_bank",
    "UpdateVerifiedBank": ".update_verified_bank",
    "VerifyMicroDeposits": ".verify_micro_deposits",
    "VerifyMicroDepositsAmount1": ".verify_micro_deposits_amount1",
    "VerifyMicroDepositsAmount2": ".verify_micro_deposits_amount2",
}


def __getattr__(attr_name: str) -> typing.Any:
    module_name = _dynamic_imports.get(attr_name)
    if module_name is None:
        raise AttributeError(f"No {attr_name} found in _dynamic_imports for module name -> {__name__}")
    try:
        module = import_module(module_name, __package__)
        if module_name == f".{attr_name}":
            return module
        else:
            return getattr(module, attr_name)
    except ImportError as e:
        raise ImportError(f"Failed to import {attr_name} from {module_name}: {e}") from e
    except AttributeError as e:
        raise AttributeError(f"Failed to get {attr_name} from {module_name}: {e}") from e


def __dir__():
    lazy_attrs = list(_dynamic_imports.keys())
    return sorted(lazy_attrs)


__all__ = [
    "BadRequestErrorBody",
    "CardMissingRequiredFieldsError",
    "CardMissingRequiredFieldsErrorEmbedded",
    "CardMissingRequiredFieldsErrorEmbeddedErrorsItem",
    "CreateCustomerBankFundingSourceWithAccountNumbers",
    "CreateCustomerBankFundingSourceWithAccountNumbersBankAccountType",
    "CreateCustomerBankFundingSourceWithAccountNumbersChannelsItem",
    "CreateCustomerBankFundingSourceWithAccountNumbersLinks",
    "CreateCustomerBankFundingSourceWithAccountNumbersLinksOnDemandAuthorization",
    "CreateCustomerBankFundingSourceWithPlaid",
    "CreateCustomerBankFundingSourceWithPlaidBankAccountType",
    "CreateCustomerBankFundingSourceWithPlaidChannelsItem",
    "CreateCustomerBankFundingSourceWithPlaidLinks",
    "CreateCustomerBankFundingSourceWithPlaidLinksOnDemandAuthorization",
    "CreateCustomerCardFundingSourceWithExchange",
    "CreateCustomerCardFundingSourceWithExchangeCardDetails",
    "CreateCustomerCardFundingSourceWithExchangeCardDetailsBillingAddress",
    "CreateCustomerCardFundingSourceWithExchangeLinks",
    "CreateCustomerCardFundingSourceWithExchangeLinksExchange",
    "CreateCustomerExchangeFundingSource",
    "CreateCustomerExchangeFundingSourceBankAccountType",
    "CreateCustomerExchangeFundingSourceLinks",
    "CreateCustomerExchangeFundingSourceLinksExchange",
    "CreateCustomerExchangeFundingSourceLinksOnDemandAuthorization",
    "CreateCustomerFundingSource",
    "CreateCustomerVirtualAccountFundingSource",
    "CreateCustomerVirtualAccountFundingSourceBankAccountType",
    "CreateCustomerVirtualAccountFundingSourceType",
    "DuplicateFundingSourceError",
    "ForbiddenErrorBody",
    "FundingSource",
    "FundingSourceBankUsageType",
    "FundingSourceCardDetails",
    "FundingSourceCardDetailsBillingAddress",
    "FundingSourceChannelsItem",
    "FundingSources",
    "FundingSourcesEmbedded",
    "HalLink",
    "InactiveExchangeError",
    "InvalidExchangeTokenError",
    "InvalidTokenErrorBody",
    "InvalidTokenErrorBodyEmbedded",
    "InvalidTokenErrorBodyEmbeddedErrorsItem",
    "MaximumCardsExceededError",
    "MaximumCardsExceededErrorEmbedded",
    "MaximumCardsExceededErrorEmbeddedErrorsItem",
    "NotFoundErrorBody",
    "OnDemandAuthorization",
    "OnDemandAuthorizationLinks",
    "OnDemandAuthorizationLinksSelf",
    "RemoveBank",
    "UnsupportedCardCountryError",
    "UnsupportedCardCountryErrorEmbedded",
    "UnsupportedCardCountryErrorEmbeddedErrorsItem",
    "UpdateUnverifiedBank",
    "UpdateVerifiedBank",
    "VerifyMicroDeposits",
    "VerifyMicroDepositsAmount1",
    "VerifyMicroDepositsAmount2",
]
