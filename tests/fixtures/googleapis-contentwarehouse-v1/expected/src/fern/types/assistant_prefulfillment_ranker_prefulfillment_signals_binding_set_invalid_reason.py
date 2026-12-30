

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantPrefulfillmentRankerPrefulfillmentSignalsBindingSetInvalidReason(enum.StrEnum):
    """
    BindingSet level invalid reason. This is only useful when the bindingset is invalid after running the horizontal check in HGR. More details: go/gb-infeasible.
    """

    BINDING_SET_INVALID_REASON_UNKNOWN = "BINDING_SET_INVALID_REASON_UNKNOWN"
    BINDING_SET_INVALID_REASON_PROVIDER_INFEASIBLE_FOR_INTENT = (
        "BINDING_SET_INVALID_REASON_PROVIDER_INFEASIBLE_FOR_INTENT"
    )

    def visit(
        self,
        binding_set_invalid_reason_unknown: typing.Callable[[], T_Result],
        binding_set_invalid_reason_provider_infeasible_for_intent: typing.Callable[[], T_Result],
    ) -> T_Result:
        if (
            self
            is AssistantPrefulfillmentRankerPrefulfillmentSignalsBindingSetInvalidReason.BINDING_SET_INVALID_REASON_UNKNOWN
        ):
            return binding_set_invalid_reason_unknown()
        if (
            self
            is AssistantPrefulfillmentRankerPrefulfillmentSignalsBindingSetInvalidReason.BINDING_SET_INVALID_REASON_PROVIDER_INFEASIBLE_FOR_INTENT
        ):
            return binding_set_invalid_reason_provider_infeasible_for_intent()
