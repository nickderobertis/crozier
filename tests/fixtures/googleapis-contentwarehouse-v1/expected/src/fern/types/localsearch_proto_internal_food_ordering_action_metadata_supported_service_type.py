

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LocalsearchProtoInternalFoodOrderingActionMetadataSupportedServiceType(enum.StrEnum):
    """
    Food ordering service type.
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
        if self is LocalsearchProtoInternalFoodOrderingActionMetadataSupportedServiceType.UNKNOWN_TYPE:
            return unknown_type()
        if self is LocalsearchProtoInternalFoodOrderingActionMetadataSupportedServiceType.DELIVERY:
            return delivery()
        if self is LocalsearchProtoInternalFoodOrderingActionMetadataSupportedServiceType.PICKUP:
            return pickup()
        if self is LocalsearchProtoInternalFoodOrderingActionMetadataSupportedServiceType.ANY_TYPE:
            return any_type()
