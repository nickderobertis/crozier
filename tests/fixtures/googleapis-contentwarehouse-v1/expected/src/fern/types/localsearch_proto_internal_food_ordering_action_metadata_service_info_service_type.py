

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LocalsearchProtoInternalFoodOrderingActionMetadataServiceInfoServiceType(enum.StrEnum):
    """
    Food ordering service type. Please note that only ServiceType.PICKUP and ServiceType.DELIVERY are valid values for this field.
    """

    UNKNOWN_TYPE = "UNKNOWN_TYPE"
    DELIVERY = "DELIVERY"
    PICKUP = "PICKUP"
    ANY_TYPE = "ANY_TYPE"

    def visit(
        self,
        unknown_type: typing.Callable[[], T_Result],
        delivery: typing.Callable[[], T_Result],
        pickup: typing.Callable[[], T_Result],
        any_type: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LocalsearchProtoInternalFoodOrderingActionMetadataServiceInfoServiceType.UNKNOWN_TYPE:
            return unknown_type()
        if self is LocalsearchProtoInternalFoodOrderingActionMetadataServiceInfoServiceType.DELIVERY:
            return delivery()
        if self is LocalsearchProtoInternalFoodOrderingActionMetadataServiceInfoServiceType.PICKUP:
            return pickup()
        if self is LocalsearchProtoInternalFoodOrderingActionMetadataServiceInfoServiceType.ANY_TYPE:
            return any_type()
