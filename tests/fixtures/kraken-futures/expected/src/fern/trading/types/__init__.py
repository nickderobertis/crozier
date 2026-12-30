



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .edit_order_trailing_stop_deviation_unit import EditOrderTrailingStopDeviationUnit
    from .get_derivatives_api_v3assignmentprogram_current_response import (
        GetDerivativesApiV3AssignmentprogramCurrentResponse,
    )
    from .get_derivatives_api_v3assignmentprogram_history_response import (
        GetDerivativesApiV3AssignmentprogramHistoryResponse,
    )
    from .get_derivatives_api_v3fills_response import GetDerivativesApiV3FillsResponse
    from .get_derivatives_api_v3historicalfundingrates_response import GetDerivativesApiV3HistoricalfundingratesResponse
    from .get_derivatives_api_v3initialmargin_maxordersize_request_order_type import (
        GetDerivativesApiV3InitialmarginMaxordersizeRequestOrderType,
    )
    from .get_derivatives_api_v3initialmargin_request_order_type import GetDerivativesApiV3InitialmarginRequestOrderType
    from .get_derivatives_api_v3initialmargin_request_side import GetDerivativesApiV3InitialmarginRequestSide
    from .get_derivatives_api_v3leveragepreferences_response import GetDerivativesApiV3LeveragepreferencesResponse
    from .get_derivatives_api_v3notifications_response import GetDerivativesApiV3NotificationsResponse
    from .get_derivatives_api_v3pnlpreferences_response import GetDerivativesApiV3PnlpreferencesResponse
    from .get_derivatives_api_v3self_trade_strategy_response import GetDerivativesApiV3SelfTradeStrategyResponse
    from .get_derivatives_api_v3self_trade_strategy_response_strategy import (
        GetDerivativesApiV3SelfTradeStrategyResponseStrategy,
    )
    from .post_derivatives_api_v3assignmentprogram_add_response import PostDerivativesApiV3AssignmentprogramAddResponse
    from .post_derivatives_api_v3assignmentprogram_delete_response import (
        PostDerivativesApiV3AssignmentprogramDeleteResponse,
    )
    from .put_derivatives_api_v3self_trade_strategy_request_startegy import (
        PutDerivativesApiV3SelfTradeStrategyRequestStartegy,
    )
    from .put_derivatives_api_v3self_trade_strategy_response import PutDerivativesApiV3SelfTradeStrategyResponse
    from .put_derivatives_api_v3self_trade_strategy_response_strategy import (
        PutDerivativesApiV3SelfTradeStrategyResponseStrategy,
    )
    from .send_order_request_limit_price_offset_unit import SendOrderRequestLimitPriceOffsetUnit
    from .send_order_request_order_type import SendOrderRequestOrderType
    from .send_order_request_side import SendOrderRequestSide
    from .send_order_request_trailing_stop_deviation_unit import SendOrderRequestTrailingStopDeviationUnit
    from .send_order_request_trigger_signal import SendOrderRequestTriggerSignal
_dynamic_imports: typing.Dict[str, str] = {
    "EditOrderTrailingStopDeviationUnit": ".edit_order_trailing_stop_deviation_unit",
    "GetDerivativesApiV3AssignmentprogramCurrentResponse": ".get_derivatives_api_v3assignmentprogram_current_response",
    "GetDerivativesApiV3AssignmentprogramHistoryResponse": ".get_derivatives_api_v3assignmentprogram_history_response",
    "GetDerivativesApiV3FillsResponse": ".get_derivatives_api_v3fills_response",
    "GetDerivativesApiV3HistoricalfundingratesResponse": ".get_derivatives_api_v3historicalfundingrates_response",
    "GetDerivativesApiV3InitialmarginMaxordersizeRequestOrderType": ".get_derivatives_api_v3initialmargin_maxordersize_request_order_type",
    "GetDerivativesApiV3InitialmarginRequestOrderType": ".get_derivatives_api_v3initialmargin_request_order_type",
    "GetDerivativesApiV3InitialmarginRequestSide": ".get_derivatives_api_v3initialmargin_request_side",
    "GetDerivativesApiV3LeveragepreferencesResponse": ".get_derivatives_api_v3leveragepreferences_response",
    "GetDerivativesApiV3NotificationsResponse": ".get_derivatives_api_v3notifications_response",
    "GetDerivativesApiV3PnlpreferencesResponse": ".get_derivatives_api_v3pnlpreferences_response",
    "GetDerivativesApiV3SelfTradeStrategyResponse": ".get_derivatives_api_v3self_trade_strategy_response",
    "GetDerivativesApiV3SelfTradeStrategyResponseStrategy": ".get_derivatives_api_v3self_trade_strategy_response_strategy",
    "PostDerivativesApiV3AssignmentprogramAddResponse": ".post_derivatives_api_v3assignmentprogram_add_response",
    "PostDerivativesApiV3AssignmentprogramDeleteResponse": ".post_derivatives_api_v3assignmentprogram_delete_response",
    "PutDerivativesApiV3SelfTradeStrategyRequestStartegy": ".put_derivatives_api_v3self_trade_strategy_request_startegy",
    "PutDerivativesApiV3SelfTradeStrategyResponse": ".put_derivatives_api_v3self_trade_strategy_response",
    "PutDerivativesApiV3SelfTradeStrategyResponseStrategy": ".put_derivatives_api_v3self_trade_strategy_response_strategy",
    "SendOrderRequestLimitPriceOffsetUnit": ".send_order_request_limit_price_offset_unit",
    "SendOrderRequestOrderType": ".send_order_request_order_type",
    "SendOrderRequestSide": ".send_order_request_side",
    "SendOrderRequestTrailingStopDeviationUnit": ".send_order_request_trailing_stop_deviation_unit",
    "SendOrderRequestTriggerSignal": ".send_order_request_trigger_signal",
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
