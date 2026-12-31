



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .track_lead_response import TrackLeadResponse
    from .track_lead_response_click import TrackLeadResponseClick
    from .track_lead_response_customer import TrackLeadResponseCustomer
    from .track_sale_request_payment_processor import TrackSaleRequestPaymentProcessor
    from .track_sale_response import TrackSaleResponse
    from .track_sale_response_customer import TrackSaleResponseCustomer
    from .track_sale_response_sale import TrackSaleResponseSale
_dynamic_imports: typing.Dict[str, str] = {
    "TrackLeadResponse": ".track_lead_response",
    "TrackLeadResponseClick": ".track_lead_response_click",
    "TrackLeadResponseCustomer": ".track_lead_response_customer",
    "TrackSaleRequestPaymentProcessor": ".track_sale_request_payment_processor",
    "TrackSaleResponse": ".track_sale_response",
    "TrackSaleResponseCustomer": ".track_sale_response_customer",
    "TrackSaleResponseSale": ".track_sale_response_sale",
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
    "TrackLeadResponse",
    "TrackLeadResponseClick",
    "TrackLeadResponseCustomer",
    "TrackSaleRequestPaymentProcessor",
    "TrackSaleResponse",
    "TrackSaleResponseCustomer",
    "TrackSaleResponseSale",
]
