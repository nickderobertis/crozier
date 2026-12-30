



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_funding_source_balance_response import GetFundingSourceBalanceResponse
    from .get_funding_source_balance_response_balance import GetFundingSourceBalanceResponseBalance
    from .get_funding_source_balance_response_balance_balance import GetFundingSourceBalanceResponseBalanceBalance
    from .get_funding_source_balance_response_balance_total import GetFundingSourceBalanceResponseBalanceTotal
    from .get_funding_source_balance_response_closing import GetFundingSourceBalanceResponseClosing
    from .get_funding_source_balance_response_closing_available import GetFundingSourceBalanceResponseClosingAvailable
    from .get_funding_source_balance_response_closing_closing import GetFundingSourceBalanceResponseClosingClosing
    from .get_funding_source_balance_response_closing_links import GetFundingSourceBalanceResponseClosingLinks
    from .get_funding_source_balance_response_closing_links_funding_source import (
        GetFundingSourceBalanceResponseClosingLinksFundingSource,
    )
    from .get_funding_source_balance_response_closing_links_self import GetFundingSourceBalanceResponseClosingLinksSelf
    from .get_funding_source_balance_response_links import GetFundingSourceBalanceResponseLinks
    from .get_funding_source_balance_response_links_available import GetFundingSourceBalanceResponseLinksAvailable
    from .get_funding_source_balance_response_links_links import GetFundingSourceBalanceResponseLinksLinks
    from .get_funding_source_balance_response_links_links_funding_source import (
        GetFundingSourceBalanceResponseLinksLinksFundingSource,
    )
    from .get_funding_source_balance_response_links_links_self import GetFundingSourceBalanceResponseLinksLinksSelf
    from .get_micro_deposits_response import GetMicroDepositsResponse
    from .get_micro_deposits_response_failure import GetMicroDepositsResponseFailure
    from .get_van_routing_response import GetVanRoutingResponse
    from .initiate_or_verify_micro_deposits_request_body import InitiateOrVerifyMicroDepositsRequestBody
    from .initiate_or_verify_micro_deposits_response import InitiateOrVerifyMicroDepositsResponse
    from .initiate_or_verify_micro_deposits_response_links import InitiateOrVerifyMicroDepositsResponseLinks
    from .initiate_or_verify_micro_deposits_response_links_self import InitiateOrVerifyMicroDepositsResponseLinksSelf
    from .update_or_remove_funding_source_request_body import UpdateOrRemoveFundingSourceRequestBody
_dynamic_imports: typing.Dict[str, str] = {
    "GetFundingSourceBalanceResponse": ".get_funding_source_balance_response",
    "GetFundingSourceBalanceResponseBalance": ".get_funding_source_balance_response_balance",
    "GetFundingSourceBalanceResponseBalanceBalance": ".get_funding_source_balance_response_balance_balance",
    "GetFundingSourceBalanceResponseBalanceTotal": ".get_funding_source_balance_response_balance_total",
    "GetFundingSourceBalanceResponseClosing": ".get_funding_source_balance_response_closing",
    "GetFundingSourceBalanceResponseClosingAvailable": ".get_funding_source_balance_response_closing_available",
    "GetFundingSourceBalanceResponseClosingClosing": ".get_funding_source_balance_response_closing_closing",
    "GetFundingSourceBalanceResponseClosingLinks": ".get_funding_source_balance_response_closing_links",
    "GetFundingSourceBalanceResponseClosingLinksFundingSource": ".get_funding_source_balance_response_closing_links_funding_source",
    "GetFundingSourceBalanceResponseClosingLinksSelf": ".get_funding_source_balance_response_closing_links_self",
    "GetFundingSourceBalanceResponseLinks": ".get_funding_source_balance_response_links",
    "GetFundingSourceBalanceResponseLinksAvailable": ".get_funding_source_balance_response_links_available",
    "GetFundingSourceBalanceResponseLinksLinks": ".get_funding_source_balance_response_links_links",
    "GetFundingSourceBalanceResponseLinksLinksFundingSource": ".get_funding_source_balance_response_links_links_funding_source",
    "GetFundingSourceBalanceResponseLinksLinksSelf": ".get_funding_source_balance_response_links_links_self",
    "GetMicroDepositsResponse": ".get_micro_deposits_response",
    "GetMicroDepositsResponseFailure": ".get_micro_deposits_response_failure",
    "GetVanRoutingResponse": ".get_van_routing_response",
    "InitiateOrVerifyMicroDepositsRequestBody": ".initiate_or_verify_micro_deposits_request_body",
    "InitiateOrVerifyMicroDepositsResponse": ".initiate_or_verify_micro_deposits_response",
    "InitiateOrVerifyMicroDepositsResponseLinks": ".initiate_or_verify_micro_deposits_response_links",
    "InitiateOrVerifyMicroDepositsResponseLinksSelf": ".initiate_or_verify_micro_deposits_response_links_self",
    "UpdateOrRemoveFundingSourceRequestBody": ".update_or_remove_funding_source_request_body",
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
    "GetFundingSourceBalanceResponse",
    "GetFundingSourceBalanceResponseBalance",
    "GetFundingSourceBalanceResponseBalanceBalance",
    "GetFundingSourceBalanceResponseBalanceTotal",
    "GetFundingSourceBalanceResponseClosing",
    "GetFundingSourceBalanceResponseClosingAvailable",
    "GetFundingSourceBalanceResponseClosingClosing",
    "GetFundingSourceBalanceResponseClosingLinks",
    "GetFundingSourceBalanceResponseClosingLinksFundingSource",
    "GetFundingSourceBalanceResponseClosingLinksSelf",
    "GetFundingSourceBalanceResponseLinks",
    "GetFundingSourceBalanceResponseLinksAvailable",
    "GetFundingSourceBalanceResponseLinksLinks",
    "GetFundingSourceBalanceResponseLinksLinksFundingSource",
    "GetFundingSourceBalanceResponseLinksLinksSelf",
    "GetMicroDepositsResponse",
    "GetMicroDepositsResponseFailure",
    "GetVanRoutingResponse",
    "InitiateOrVerifyMicroDepositsRequestBody",
    "InitiateOrVerifyMicroDepositsResponse",
    "InitiateOrVerifyMicroDepositsResponseLinks",
    "InitiateOrVerifyMicroDepositsResponseLinksSelf",
    "UpdateOrRemoveFundingSourceRequestBody",
]
