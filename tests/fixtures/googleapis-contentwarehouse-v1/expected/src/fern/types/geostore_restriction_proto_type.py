

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreRestrictionProtoType(enum.StrEnum):
    """
    LINT.ThenChange(//depot/google3/google/geo/entities/v1/fields/segment.proto) clang-format on The type of restriction. This is not a condition, but rather tells you what kind of restriction it is. This field should always be set.
    """

    RESTRICTION_TRAVEL_RESTRICTED = "RESTRICTION_TRAVEL_RESTRICTED"
    RESTRICTION_ILLEGAL = "RESTRICTION_ILLEGAL"
    RESTRICTION_PHYSICAL = "RESTRICTION_PHYSICAL"
    RESTRICTION_LOGICAL = "RESTRICTION_LOGICAL"
    RESTRICTION_GATE = "RESTRICTION_GATE"
    RESTRICTION_CONSTRUCTION = "RESTRICTION_CONSTRUCTION"
    RESTRICTION_SEASONAL_CLOSURE = "RESTRICTION_SEASONAL_CLOSURE"
    RESTRICTION_PRIVATE = "RESTRICTION_PRIVATE"
    RESTRICTION_WRONG_WAY = "RESTRICTION_WRONG_WAY"
    RESTRICTION_TERMINAL = "RESTRICTION_TERMINAL"
    RESTRICTION_PAYMENT_REQUIRED = "RESTRICTION_PAYMENT_REQUIRED"
    RESTRICTION_TOLL_BOOTH = "RESTRICTION_TOLL_BOOTH"
    RESTRICTION_USAGE_FEE_REQUIRED = "RESTRICTION_USAGE_FEE_REQUIRED"
    RESTRICTION_ENTRANCE_FEE_REQUIRED = "RESTRICTION_ENTRANCE_FEE_REQUIRED"
    RESTRICTION_VIGNETTE_REQUIRED = "RESTRICTION_VIGNETTE_REQUIRED"
    RESTRICTION_ADVISORY = "RESTRICTION_ADVISORY"
    RESTRICTION_HIGH_CRIME = "RESTRICTION_HIGH_CRIME"
    RESTRICTION_POLITICALLY_SENSITIVE = "RESTRICTION_POLITICALLY_SENSITIVE"
    RESTRICTION_DISTURBED_BY_MAINTENANCE = "RESTRICTION_DISTURBED_BY_MAINTENANCE"
    RESTRICTION_CHECKPOINT = "RESTRICTION_CHECKPOINT"
    RESTRICTION_REGION_SPECIFIC = "RESTRICTION_REGION_SPECIFIC"

    def visit(
        self,
        restriction_travel_restricted: typing.Callable[[], T_Result],
        restriction_illegal: typing.Callable[[], T_Result],
        restriction_physical: typing.Callable[[], T_Result],
        restriction_logical: typing.Callable[[], T_Result],
        restriction_gate: typing.Callable[[], T_Result],
        restriction_construction: typing.Callable[[], T_Result],
        restriction_seasonal_closure: typing.Callable[[], T_Result],
        restriction_private: typing.Callable[[], T_Result],
        restriction_wrong_way: typing.Callable[[], T_Result],
        restriction_terminal: typing.Callable[[], T_Result],
        restriction_payment_required: typing.Callable[[], T_Result],
        restriction_toll_booth: typing.Callable[[], T_Result],
        restriction_usage_fee_required: typing.Callable[[], T_Result],
        restriction_entrance_fee_required: typing.Callable[[], T_Result],
        restriction_vignette_required: typing.Callable[[], T_Result],
        restriction_advisory: typing.Callable[[], T_Result],
        restriction_high_crime: typing.Callable[[], T_Result],
        restriction_politically_sensitive: typing.Callable[[], T_Result],
        restriction_disturbed_by_maintenance: typing.Callable[[], T_Result],
        restriction_checkpoint: typing.Callable[[], T_Result],
        restriction_region_specific: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreRestrictionProtoType.RESTRICTION_TRAVEL_RESTRICTED:
            return restriction_travel_restricted()
        if self is GeostoreRestrictionProtoType.RESTRICTION_ILLEGAL:
            return restriction_illegal()
        if self is GeostoreRestrictionProtoType.RESTRICTION_PHYSICAL:
            return restriction_physical()
        if self is GeostoreRestrictionProtoType.RESTRICTION_LOGICAL:
            return restriction_logical()
        if self is GeostoreRestrictionProtoType.RESTRICTION_GATE:
            return restriction_gate()
        if self is GeostoreRestrictionProtoType.RESTRICTION_CONSTRUCTION:
            return restriction_construction()
        if self is GeostoreRestrictionProtoType.RESTRICTION_SEASONAL_CLOSURE:
            return restriction_seasonal_closure()
        if self is GeostoreRestrictionProtoType.RESTRICTION_PRIVATE:
            return restriction_private()
        if self is GeostoreRestrictionProtoType.RESTRICTION_WRONG_WAY:
            return restriction_wrong_way()
        if self is GeostoreRestrictionProtoType.RESTRICTION_TERMINAL:
            return restriction_terminal()
        if self is GeostoreRestrictionProtoType.RESTRICTION_PAYMENT_REQUIRED:
            return restriction_payment_required()
        if self is GeostoreRestrictionProtoType.RESTRICTION_TOLL_BOOTH:
            return restriction_toll_booth()
        if self is GeostoreRestrictionProtoType.RESTRICTION_USAGE_FEE_REQUIRED:
            return restriction_usage_fee_required()
        if self is GeostoreRestrictionProtoType.RESTRICTION_ENTRANCE_FEE_REQUIRED:
            return restriction_entrance_fee_required()
        if self is GeostoreRestrictionProtoType.RESTRICTION_VIGNETTE_REQUIRED:
            return restriction_vignette_required()
        if self is GeostoreRestrictionProtoType.RESTRICTION_ADVISORY:
            return restriction_advisory()
        if self is GeostoreRestrictionProtoType.RESTRICTION_HIGH_CRIME:
            return restriction_high_crime()
        if self is GeostoreRestrictionProtoType.RESTRICTION_POLITICALLY_SENSITIVE:
            return restriction_politically_sensitive()
        if self is GeostoreRestrictionProtoType.RESTRICTION_DISTURBED_BY_MAINTENANCE:
            return restriction_disturbed_by_maintenance()
        if self is GeostoreRestrictionProtoType.RESTRICTION_CHECKPOINT:
            return restriction_checkpoint()
        if self is GeostoreRestrictionProtoType.RESTRICTION_REGION_SPECIFIC:
            return restriction_region_specific()
