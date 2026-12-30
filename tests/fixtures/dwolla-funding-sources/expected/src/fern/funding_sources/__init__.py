



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        GetFundingSourceBalanceResponse,
        GetFundingSourceBalanceResponseBalance,
        GetFundingSourceBalanceResponseBalanceBalance,
        GetFundingSourceBalanceResponseBalanceTotal,
        GetFundingSourceBalanceResponseClosing,
        GetFundingSourceBalanceResponseClosingAvailable,
        GetFundingSourceBalanceResponseClosingClosing,
        GetFundingSourceBalanceResponseClosingLinks,
        GetFundingSourceBalanceResponseClosingLinksFundingSource,
        GetFundingSourceBalanceResponseClosingLinksSelf,
        GetFundingSourceBalanceResponseLinks,
        GetFundingSourceBalanceResponseLinksAvailable,
        GetFundingSourceBalanceResponseLinksLinks,
        GetFundingSourceBalanceResponseLinksLinksFundingSource,
        GetFundingSourceBalanceResponseLinksLinksSelf,
        GetMicroDepositsResponse,
        GetMicroDepositsResponseFailure,
        GetVanRoutingResponse,
        InitiateOrVerifyMicroDepositsRequestBody,
        InitiateOrVerifyMicroDepositsResponse,
        InitiateOrVerifyMicroDepositsResponseLinks,
        InitiateOrVerifyMicroDepositsResponseLinksSelf,
        UpdateOrRemoveFundingSourceRequestBody,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "GetFundingSourceBalanceResponse": ".types",
    "GetFundingSourceBalanceResponseBalance": ".types",
    "GetFundingSourceBalanceResponseBalanceBalance": ".types",
    "GetFundingSourceBalanceResponseBalanceTotal": ".types",
    "GetFundingSourceBalanceResponseClosing": ".types",
    "GetFundingSourceBalanceResponseClosingAvailable": ".types",
    "GetFundingSourceBalanceResponseClosingClosing": ".types",
    "GetFundingSourceBalanceResponseClosingLinks": ".types",
    "GetFundingSourceBalanceResponseClosingLinksFundingSource": ".types",
    "GetFundingSourceBalanceResponseClosingLinksSelf": ".types",
    "GetFundingSourceBalanceResponseLinks": ".types",
    "GetFundingSourceBalanceResponseLinksAvailable": ".types",
    "GetFundingSourceBalanceResponseLinksLinks": ".types",
    "GetFundingSourceBalanceResponseLinksLinksFundingSource": ".types",
    "GetFundingSourceBalanceResponseLinksLinksSelf": ".types",
    "GetMicroDepositsResponse": ".types",
    "GetMicroDepositsResponseFailure": ".types",
    "GetVanRoutingResponse": ".types",
    "InitiateOrVerifyMicroDepositsRequestBody": ".types",
    "InitiateOrVerifyMicroDepositsResponse": ".types",
    "InitiateOrVerifyMicroDepositsResponseLinks": ".types",
    "InitiateOrVerifyMicroDepositsResponseLinksSelf": ".types",
    "UpdateOrRemoveFundingSourceRequestBody": ".types",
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
