

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreParkingRestrictionProtoRestrictionType(enum.StrEnum):
    """
    clang-format on The type of restriction that applies at this time.
    """

    RESTRICTION_UNKNOWN = "RESTRICTION_UNKNOWN"
    RESTRICTION_PARKING = "RESTRICTION_PARKING"
    RESTRICTION_STANDING = "RESTRICTION_STANDING"
    RESTRICTION_STOPPING = "RESTRICTION_STOPPING"
    RESTRICTION_PICKUP_GOODS = "RESTRICTION_PICKUP_GOODS"
    RESTRICTION_PICKUP_PASSENGERS = "RESTRICTION_PICKUP_PASSENGERS"

    def visit(
        self,
        restriction_unknown: typing.Callable[[], T_Result],
        restriction_parking: typing.Callable[[], T_Result],
        restriction_standing: typing.Callable[[], T_Result],
        restriction_stopping: typing.Callable[[], T_Result],
        restriction_pickup_goods: typing.Callable[[], T_Result],
        restriction_pickup_passengers: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreParkingRestrictionProtoRestrictionType.RESTRICTION_UNKNOWN:
            return restriction_unknown()
        if self is GeostoreParkingRestrictionProtoRestrictionType.RESTRICTION_PARKING:
            return restriction_parking()
        if self is GeostoreParkingRestrictionProtoRestrictionType.RESTRICTION_STANDING:
            return restriction_standing()
        if self is GeostoreParkingRestrictionProtoRestrictionType.RESTRICTION_STOPPING:
            return restriction_stopping()
        if self is GeostoreParkingRestrictionProtoRestrictionType.RESTRICTION_PICKUP_GOODS:
            return restriction_pickup_goods()
        if self is GeostoreParkingRestrictionProtoRestrictionType.RESTRICTION_PICKUP_PASSENGERS:
            return restriction_pickup_passengers()
