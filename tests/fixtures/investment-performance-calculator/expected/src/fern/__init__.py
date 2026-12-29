



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        BatchCalculationResponse,
        BatchCalculationResponseResultsValue,
        BatchCalculationResponseResultsValueError,
        CalculatePerformanceResponse,
        Error,
        GetPortfoliosIdResponse,
        Item,
        PaginatedResponse,
        Portfolio,
        PortfolioStatus,
        PostPortfoliosResponse,
        PutPortfoliosIdResponse,
        Transaction,
        TransactionTransactionType,
        UpdatePortfolioRequestStatus,
    )
    from .errors import BadRequestError, InternalServerError, NotFoundError, UnauthorizedError
    from . import items, performance, portfolios, transactions
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .environment import FernApiEnvironment
    from .items import GetPortfoliosIdItemsRequestStatus, GetPortfoliosIdItemsResponse
    from .performance import GetPortfoliosIdPerformanceTimeSeriesRequestInterval
    from .transactions import GetItemsIdTransactionsRequestStatus, GetItemsIdTransactionsResponse
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "AsyncFernApi": ".client",
    "BadRequestError": ".errors",
    "BatchCalculationResponse": ".types",
    "BatchCalculationResponseResultsValue": ".types",
    "BatchCalculationResponseResultsValueError": ".types",
    "CalculatePerformanceResponse": ".types",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "Error": ".types",
    "FernApi": ".client",
    "FernApiEnvironment": ".environment",
    "GetItemsIdTransactionsRequestStatus": ".transactions",
    "GetItemsIdTransactionsResponse": ".transactions",
    "GetPortfoliosIdItemsRequestStatus": ".items",
    "GetPortfoliosIdItemsResponse": ".items",
    "GetPortfoliosIdPerformanceTimeSeriesRequestInterval": ".performance",
    "GetPortfoliosIdResponse": ".types",
    "InternalServerError": ".errors",
    "Item": ".types",
    "NotFoundError": ".errors",
    "PaginatedResponse": ".types",
    "Portfolio": ".types",
    "PortfolioStatus": ".types",
    "PostPortfoliosResponse": ".types",
    "PutPortfoliosIdResponse": ".types",
    "Transaction": ".types",
    "TransactionTransactionType": ".types",
    "UnauthorizedError": ".errors",
    "UpdatePortfolioRequestStatus": ".types",
    "__version__": ".version",
    "items": ".items",
    "performance": ".performance",
    "portfolios": ".portfolios",
    "transactions": ".transactions",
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
    "AsyncFernApi",
    "BadRequestError",
    "BatchCalculationResponse",
    "BatchCalculationResponseResultsValue",
    "BatchCalculationResponseResultsValueError",
    "CalculatePerformanceResponse",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "Error",
    "FernApi",
    "FernApiEnvironment",
    "GetItemsIdTransactionsRequestStatus",
    "GetItemsIdTransactionsResponse",
    "GetPortfoliosIdItemsRequestStatus",
    "GetPortfoliosIdItemsResponse",
    "GetPortfoliosIdPerformanceTimeSeriesRequestInterval",
    "GetPortfoliosIdResponse",
    "InternalServerError",
    "Item",
    "NotFoundError",
    "PaginatedResponse",
    "Portfolio",
    "PortfolioStatus",
    "PostPortfoliosResponse",
    "PutPortfoliosIdResponse",
    "Transaction",
    "TransactionTransactionType",
    "UnauthorizedError",
    "UpdatePortfolioRequestStatus",
    "__version__",
    "items",
    "performance",
    "portfolios",
    "transactions",
]
