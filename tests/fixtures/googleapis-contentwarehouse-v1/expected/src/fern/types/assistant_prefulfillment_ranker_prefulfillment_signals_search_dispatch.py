

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantPrefulfillmentRankerPrefulfillmentSignalsSearchDispatch(enum.StrEnum):
    """
    The determination made by the SearchDispatchingConfig as to whether and how this interpretation should be dispatched to Search.
    """

    UNKNOWN = "UNKNOWN"
    NONE = "NONE"
    BRIDGE_API = "BRIDGE_API"
    FULFILL_INTENT = "FULFILL_INTENT"
    EMIT_ONLY = "EMIT_ONLY"
    COUNTERFACTUAL_LOG_ONLY = "COUNTERFACTUAL_LOG_ONLY"
    CAPACITY_ACCOUNTING = "CAPACITY_ACCOUNTING"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        none: typing.Callable[[], T_Result],
        bridge_api: typing.Callable[[], T_Result],
        fulfill_intent: typing.Callable[[], T_Result],
        emit_only: typing.Callable[[], T_Result],
        counterfactual_log_only: typing.Callable[[], T_Result],
        capacity_accounting: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantPrefulfillmentRankerPrefulfillmentSignalsSearchDispatch.UNKNOWN:
            return unknown()
        if self is AssistantPrefulfillmentRankerPrefulfillmentSignalsSearchDispatch.NONE:
            return none()
        if self is AssistantPrefulfillmentRankerPrefulfillmentSignalsSearchDispatch.BRIDGE_API:
            return bridge_api()
        if self is AssistantPrefulfillmentRankerPrefulfillmentSignalsSearchDispatch.FULFILL_INTENT:
            return fulfill_intent()
        if self is AssistantPrefulfillmentRankerPrefulfillmentSignalsSearchDispatch.EMIT_ONLY:
            return emit_only()
        if self is AssistantPrefulfillmentRankerPrefulfillmentSignalsSearchDispatch.COUNTERFACTUAL_LOG_ONLY:
            return counterfactual_log_only()
        if self is AssistantPrefulfillmentRankerPrefulfillmentSignalsSearchDispatch.CAPACITY_ACCOUNTING:
            return capacity_accounting()
