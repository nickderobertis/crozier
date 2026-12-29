



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_api_history_v3account_log_request_sort import GetApiHistoryV3AccountLogRequestSort
    from .get_api_history_v3account_log_response import GetApiHistoryV3AccountLogResponse
    from .get_api_history_v3executions_request_sort import GetApiHistoryV3ExecutionsRequestSort
    from .get_api_history_v3market_tradeable_executions_request_sort import (
        GetApiHistoryV3MarketTradeableExecutionsRequestSort,
    )
    from .get_api_history_v3market_tradeable_orders_request_sort import GetApiHistoryV3MarketTradeableOrdersRequestSort
    from .get_api_history_v3market_tradeable_price_request_sort import GetApiHistoryV3MarketTradeablePriceRequestSort
    from .get_api_history_v3orders_request_sort import GetApiHistoryV3OrdersRequestSort
    from .get_api_history_v3triggers_request_sort import GetApiHistoryV3TriggersRequestSort
_dynamic_imports: typing.Dict[str, str] = {
    "GetApiHistoryV3AccountLogRequestSort": ".get_api_history_v3account_log_request_sort",
    "GetApiHistoryV3AccountLogResponse": ".get_api_history_v3account_log_response",
    "GetApiHistoryV3ExecutionsRequestSort": ".get_api_history_v3executions_request_sort",
    "GetApiHistoryV3MarketTradeableExecutionsRequestSort": ".get_api_history_v3market_tradeable_executions_request_sort",
    "GetApiHistoryV3MarketTradeableOrdersRequestSort": ".get_api_history_v3market_tradeable_orders_request_sort",
    "GetApiHistoryV3MarketTradeablePriceRequestSort": ".get_api_history_v3market_tradeable_price_request_sort",
    "GetApiHistoryV3OrdersRequestSort": ".get_api_history_v3orders_request_sort",
    "GetApiHistoryV3TriggersRequestSort": ".get_api_history_v3triggers_request_sort",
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
    "GetApiHistoryV3AccountLogRequestSort",
    "GetApiHistoryV3AccountLogResponse",
    "GetApiHistoryV3ExecutionsRequestSort",
    "GetApiHistoryV3MarketTradeableExecutionsRequestSort",
    "GetApiHistoryV3MarketTradeableOrdersRequestSort",
    "GetApiHistoryV3MarketTradeablePriceRequestSort",
    "GetApiHistoryV3OrdersRequestSort",
    "GetApiHistoryV3TriggersRequestSort",
]
