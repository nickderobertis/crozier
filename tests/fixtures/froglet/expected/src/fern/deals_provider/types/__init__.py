



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .create_deal_request_kind import CreateDealRequestKind
    from .create_deal_request_submission import CreateDealRequestSubmission
    from .create_quote_request_kind import CreateQuoteRequestKind
    from .create_quote_request_submission import CreateQuoteRequestSubmission
    from .create_quote_response import CreateQuoteResponse
_dynamic_imports: typing.Dict[str, str] = {
    "CreateDealRequestKind": ".create_deal_request_kind",
    "CreateDealRequestSubmission": ".create_deal_request_submission",
    "CreateQuoteRequestKind": ".create_quote_request_kind",
    "CreateQuoteRequestSubmission": ".create_quote_request_submission",
    "CreateQuoteResponse": ".create_quote_response",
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
    "CreateDealRequestKind",
    "CreateDealRequestSubmission",
    "CreateQuoteRequestKind",
    "CreateQuoteRequestSubmission",
    "CreateQuoteResponse",
]
