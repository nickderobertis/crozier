



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .batch_calculation_response import BatchCalculationResponse
    from .batch_calculation_response_results_value import BatchCalculationResponseResultsValue
    from .batch_calculation_response_results_value_error import BatchCalculationResponseResultsValueError
    from .calculate_performance_response import CalculatePerformanceResponse
    from .error import Error
    from .get_portfolios_id_response import GetPortfoliosIdResponse
    from .item import Item
    from .paginated_response import PaginatedResponse
    from .portfolio import Portfolio
    from .portfolio_status import PortfolioStatus
    from .post_portfolios_response import PostPortfoliosResponse
    from .put_portfolios_id_response import PutPortfoliosIdResponse
    from .transaction import Transaction
    from .transaction_transaction_type import TransactionTransactionType
    from .update_portfolio_request_status import UpdatePortfolioRequestStatus
_dynamic_imports: typing.Dict[str, str] = {
    "BatchCalculationResponse": ".batch_calculation_response",
    "BatchCalculationResponseResultsValue": ".batch_calculation_response_results_value",
    "BatchCalculationResponseResultsValueError": ".batch_calculation_response_results_value_error",
    "CalculatePerformanceResponse": ".calculate_performance_response",
    "Error": ".error",
    "GetPortfoliosIdResponse": ".get_portfolios_id_response",
    "Item": ".item",
    "PaginatedResponse": ".paginated_response",
    "Portfolio": ".portfolio",
    "PortfolioStatus": ".portfolio_status",
    "PostPortfoliosResponse": ".post_portfolios_response",
    "PutPortfoliosIdResponse": ".put_portfolios_id_response",
    "Transaction": ".transaction",
    "TransactionTransactionType": ".transaction_transaction_type",
    "UpdatePortfolioRequestStatus": ".update_portfolio_request_status",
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
    "BatchCalculationResponse",
    "BatchCalculationResponseResultsValue",
    "BatchCalculationResponseResultsValueError",
    "CalculatePerformanceResponse",
    "Error",
    "GetPortfoliosIdResponse",
    "Item",
    "PaginatedResponse",
    "Portfolio",
    "PortfolioStatus",
    "PostPortfoliosResponse",
    "PutPortfoliosIdResponse",
    "Transaction",
    "TransactionTransactionType",
    "UpdatePortfolioRequestStatus",
]
