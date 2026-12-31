



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_deal_invoice_bundle_response import GetDealInvoiceBundleResponse
    from .verify_invoice_bundle_response import VerifyInvoiceBundleResponse
    from .verify_invoice_bundle_response_issues_item import VerifyInvoiceBundleResponseIssuesItem
    from .verify_receipt_response import VerifyReceiptResponse
    from .verify_receipt_response_issues_item import VerifyReceiptResponseIssuesItem
_dynamic_imports: typing.Dict[str, str] = {
    "GetDealInvoiceBundleResponse": ".get_deal_invoice_bundle_response",
    "VerifyInvoiceBundleResponse": ".verify_invoice_bundle_response",
    "VerifyInvoiceBundleResponseIssuesItem": ".verify_invoice_bundle_response_issues_item",
    "VerifyReceiptResponse": ".verify_receipt_response",
    "VerifyReceiptResponseIssuesItem": ".verify_receipt_response_issues_item",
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
    "GetDealInvoiceBundleResponse",
    "VerifyInvoiceBundleResponse",
    "VerifyInvoiceBundleResponseIssuesItem",
    "VerifyReceiptResponse",
    "VerifyReceiptResponseIssuesItem",
]
