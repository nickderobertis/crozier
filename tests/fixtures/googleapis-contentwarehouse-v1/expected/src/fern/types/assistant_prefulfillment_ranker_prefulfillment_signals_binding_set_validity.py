

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantPrefulfillmentRankerPrefulfillmentSignalsBindingSetValidity(enum.StrEnum):
    """
    BindingSet level validity. When one of the GPs returns invalid resolution, or the combined bindingset is invalid, this enum will indidate the validity. More details: go/gb-infeasible.
    """

    BINDING_SET_VALIDITY_UNKNOWN = "BINDING_SET_VALIDITY_UNKNOWN"
    BINDING_SET_VALIDITY_VALID = "BINDING_SET_VALIDITY_VALID"
    BINDING_SET_VALIDITY_INVALID_RESOLUTIONS = "BINDING_SET_VALIDITY_INVALID_RESOLUTIONS"
    BINDING_SET_VALIDITY_INFEASIBLE_JOINT_GROUNDING = "BINDING_SET_VALIDITY_INFEASIBLE_JOINT_GROUNDING"

    def visit(
        self,
        binding_set_validity_unknown: typing.Callable[[], T_Result],
        binding_set_validity_valid: typing.Callable[[], T_Result],
        binding_set_validity_invalid_resolutions: typing.Callable[[], T_Result],
        binding_set_validity_infeasible_joint_grounding: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantPrefulfillmentRankerPrefulfillmentSignalsBindingSetValidity.BINDING_SET_VALIDITY_UNKNOWN:
            return binding_set_validity_unknown()
        if self is AssistantPrefulfillmentRankerPrefulfillmentSignalsBindingSetValidity.BINDING_SET_VALIDITY_VALID:
            return binding_set_validity_valid()
        if (
            self
            is AssistantPrefulfillmentRankerPrefulfillmentSignalsBindingSetValidity.BINDING_SET_VALIDITY_INVALID_RESOLUTIONS
        ):
            return binding_set_validity_invalid_resolutions()
        if (
            self
            is AssistantPrefulfillmentRankerPrefulfillmentSignalsBindingSetValidity.BINDING_SET_VALIDITY_INFEASIBLE_JOINT_GROUNDING
        ):
            return binding_set_validity_infeasible_joint_grounding()
