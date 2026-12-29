



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        EditOrderTrailingStopDeviationUnit,
        GetDerivativesApiV3AssignmentprogramCurrentResponse,
        GetDerivativesApiV3AssignmentprogramHistoryResponse,
        GetDerivativesApiV3FillsResponse,
        GetDerivativesApiV3HistoricalfundingratesResponse,
        GetDerivativesApiV3InitialmarginMaxordersizeRequestOrderType,
        GetDerivativesApiV3InitialmarginRequestOrderType,
        GetDerivativesApiV3InitialmarginRequestSide,
        GetDerivativesApiV3LeveragepreferencesResponse,
        GetDerivativesApiV3NotificationsResponse,
        GetDerivativesApiV3PnlpreferencesResponse,
        GetDerivativesApiV3SelfTradeStrategyResponse,
        GetDerivativesApiV3SelfTradeStrategyResponseStrategy,
        PostDerivativesApiV3AssignmentprogramAddResponse,
        PostDerivativesApiV3AssignmentprogramDeleteResponse,
        PutDerivativesApiV3SelfTradeStrategyRequestStartegy,
        PutDerivativesApiV3SelfTradeStrategyResponse,
        PutDerivativesApiV3SelfTradeStrategyResponseStrategy,
        SendOrderRequestLimitPriceOffsetUnit,
        SendOrderRequestOrderType,
        SendOrderRequestSide,
        SendOrderRequestTrailingStopDeviationUnit,
        SendOrderRequestTriggerSignal,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "EditOrderTrailingStopDeviationUnit": ".types",
    "GetDerivativesApiV3AssignmentprogramCurrentResponse": ".types",
    "GetDerivativesApiV3AssignmentprogramHistoryResponse": ".types",
    "GetDerivativesApiV3FillsResponse": ".types",
    "GetDerivativesApiV3HistoricalfundingratesResponse": ".types",
    "GetDerivativesApiV3InitialmarginMaxordersizeRequestOrderType": ".types",
    "GetDerivativesApiV3InitialmarginRequestOrderType": ".types",
    "GetDerivativesApiV3InitialmarginRequestSide": ".types",
    "GetDerivativesApiV3LeveragepreferencesResponse": ".types",
    "GetDerivativesApiV3NotificationsResponse": ".types",
    "GetDerivativesApiV3PnlpreferencesResponse": ".types",
    "GetDerivativesApiV3SelfTradeStrategyResponse": ".types",
    "GetDerivativesApiV3SelfTradeStrategyResponseStrategy": ".types",
    "PostDerivativesApiV3AssignmentprogramAddResponse": ".types",
    "PostDerivativesApiV3AssignmentprogramDeleteResponse": ".types",
    "PutDerivativesApiV3SelfTradeStrategyRequestStartegy": ".types",
    "PutDerivativesApiV3SelfTradeStrategyResponse": ".types",
    "PutDerivativesApiV3SelfTradeStrategyResponseStrategy": ".types",
    "SendOrderRequestLimitPriceOffsetUnit": ".types",
    "SendOrderRequestOrderType": ".types",
    "SendOrderRequestSide": ".types",
    "SendOrderRequestTrailingStopDeviationUnit": ".types",
    "SendOrderRequestTriggerSignal": ".types",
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
    "EditOrderTrailingStopDeviationUnit",
    "GetDerivativesApiV3AssignmentprogramCurrentResponse",
    "GetDerivativesApiV3AssignmentprogramHistoryResponse",
    "GetDerivativesApiV3FillsResponse",
    "GetDerivativesApiV3HistoricalfundingratesResponse",
    "GetDerivativesApiV3InitialmarginMaxordersizeRequestOrderType",
    "GetDerivativesApiV3InitialmarginRequestOrderType",
    "GetDerivativesApiV3InitialmarginRequestSide",
    "GetDerivativesApiV3LeveragepreferencesResponse",
    "GetDerivativesApiV3NotificationsResponse",
    "GetDerivativesApiV3PnlpreferencesResponse",
    "GetDerivativesApiV3SelfTradeStrategyResponse",
    "GetDerivativesApiV3SelfTradeStrategyResponseStrategy",
    "PostDerivativesApiV3AssignmentprogramAddResponse",
    "PostDerivativesApiV3AssignmentprogramDeleteResponse",
    "PutDerivativesApiV3SelfTradeStrategyRequestStartegy",
    "PutDerivativesApiV3SelfTradeStrategyResponse",
    "PutDerivativesApiV3SelfTradeStrategyResponseStrategy",
    "SendOrderRequestLimitPriceOffsetUnit",
    "SendOrderRequestOrderType",
    "SendOrderRequestSide",
    "SendOrderRequestTrailingStopDeviationUnit",
    "SendOrderRequestTriggerSignal",
]
