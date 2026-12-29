



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        Amount,
        Customer,
        Error,
        FeeDescription,
        FeeDetails,
        GetCustomerResponse,
        GetCustomerResponseStatus,
        MemoType,
        PutCustomerMultipartRequest,
        PutCustomerMultipartRequestMemoType,
        Quote,
        RateFeeDetailResponse,
        RateFeeResponse,
        RateResponse,
        RateResponseRate,
        Refunds,
        RefundsPaymentsItem,
        RefundsPaymentsItemIdType,
        StatusSep24,
        StatusSep31,
        StellarId,
        StellarTransaction,
        StellarTransactionMemoType,
        StellarTransactionPaymentsItem,
        StellarTransactionPaymentsItemPaymentType,
        TransactionSep24,
        TransactionSep24Customers,
        TransactionSep24Kind,
        TransactionSep31,
        TransactionSep31Customers,
        TransactionSep31Kind,
    )
    from .errors import BadRequestError, InternalServerError, NotFoundError, UnprocessableEntityError
    from . import customers, events, rates
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .customers import GetCustomerRequestMemoType, PutCustomerRequestMemoType
    from .environment import FernApiEnvironment
    from .events import (
        EventPayload,
        EventPayloadTransaction,
        EventPayloadTransaction_24,
        EventPayloadTransaction_31,
        EventType,
    )
    from .rates import GetRatesRequestType
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "Amount": ".types",
    "AsyncFernApi": ".client",
    "BadRequestError": ".errors",
    "Customer": ".types",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "Error": ".types",
    "EventPayload": ".events",
    "EventPayloadTransaction": ".events",
    "EventPayloadTransaction_24": ".events",
    "EventPayloadTransaction_31": ".events",
    "EventType": ".events",
    "FeeDescription": ".types",
    "FeeDetails": ".types",
    "FernApi": ".client",
    "FernApiEnvironment": ".environment",
    "GetCustomerRequestMemoType": ".customers",
    "GetCustomerResponse": ".types",
    "GetCustomerResponseStatus": ".types",
    "GetRatesRequestType": ".rates",
    "InternalServerError": ".errors",
    "MemoType": ".types",
    "NotFoundError": ".errors",
    "PutCustomerMultipartRequest": ".types",
    "PutCustomerMultipartRequestMemoType": ".types",
    "PutCustomerRequestMemoType": ".customers",
    "Quote": ".types",
    "RateFeeDetailResponse": ".types",
    "RateFeeResponse": ".types",
    "RateResponse": ".types",
    "RateResponseRate": ".types",
    "Refunds": ".types",
    "RefundsPaymentsItem": ".types",
    "RefundsPaymentsItemIdType": ".types",
    "StatusSep24": ".types",
    "StatusSep31": ".types",
    "StellarId": ".types",
    "StellarTransaction": ".types",
    "StellarTransactionMemoType": ".types",
    "StellarTransactionPaymentsItem": ".types",
    "StellarTransactionPaymentsItemPaymentType": ".types",
    "TransactionSep24": ".types",
    "TransactionSep24Customers": ".types",
    "TransactionSep24Kind": ".types",
    "TransactionSep31": ".types",
    "TransactionSep31Customers": ".types",
    "TransactionSep31Kind": ".types",
    "UnprocessableEntityError": ".errors",
    "__version__": ".version",
    "customers": ".customers",
    "events": ".events",
    "rates": ".rates",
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
    "Amount",
    "AsyncFernApi",
    "BadRequestError",
    "Customer",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "Error",
    "EventPayload",
    "EventPayloadTransaction",
    "EventPayloadTransaction_24",
    "EventPayloadTransaction_31",
    "EventType",
    "FeeDescription",
    "FeeDetails",
    "FernApi",
    "FernApiEnvironment",
    "GetCustomerRequestMemoType",
    "GetCustomerResponse",
    "GetCustomerResponseStatus",
    "GetRatesRequestType",
    "InternalServerError",
    "MemoType",
    "NotFoundError",
    "PutCustomerMultipartRequest",
    "PutCustomerMultipartRequestMemoType",
    "PutCustomerRequestMemoType",
    "Quote",
    "RateFeeDetailResponse",
    "RateFeeResponse",
    "RateResponse",
    "RateResponseRate",
    "Refunds",
    "RefundsPaymentsItem",
    "RefundsPaymentsItemIdType",
    "StatusSep24",
    "StatusSep31",
    "StellarId",
    "StellarTransaction",
    "StellarTransactionMemoType",
    "StellarTransactionPaymentsItem",
    "StellarTransactionPaymentsItemPaymentType",
    "TransactionSep24",
    "TransactionSep24Customers",
    "TransactionSep24Kind",
    "TransactionSep31",
    "TransactionSep31Customers",
    "TransactionSep31Kind",
    "UnprocessableEntityError",
    "__version__",
    "customers",
    "events",
    "rates",
]
