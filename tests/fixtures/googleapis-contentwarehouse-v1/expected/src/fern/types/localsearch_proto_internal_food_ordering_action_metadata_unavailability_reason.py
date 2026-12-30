

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LocalsearchProtoInternalFoodOrderingActionMetadataUnavailabilityReason(enum.StrEnum):
    """
    Reason for unavailability of internal food ordering action. This is only present when FOPA is unavailable for a particular restaurant. When this is set, all other fields in this proto will not be populated. Note(fo-search): If there are log only partners and this particular restaurant is only supported because of log only partners, this field will not be set to NOT_INTEGRATED_WITH_FOPA.
    """

    UNKNOWN_REASON = "UNKNOWN_REASON"
    NOT_INTEGRATED_WITH_FOPA = "NOT_INTEGRATED_WITH_FOPA"
    OUT_OF_OPERATIONAL_HOURS = "OUT_OF_OPERATIONAL_HOURS"
    OUT_OF_SERVICE_AREA = "OUT_OF_SERVICE_AREA"
    PERMANENTLY_CLOSED = "PERMANENTLY_CLOSED"
    BLACKLISTED = "BLACKLISTED"
    TEMPORARILY_CLOSED = "TEMPORARILY_CLOSED"

    def visit(
        self,
        unknown_reason: typing.Callable[[], T_Result],
        not_integrated_with_fopa: typing.Callable[[], T_Result],
        out_of_operational_hours: typing.Callable[[], T_Result],
        out_of_service_area: typing.Callable[[], T_Result],
        permanently_closed: typing.Callable[[], T_Result],
        blacklisted: typing.Callable[[], T_Result],
        temporarily_closed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LocalsearchProtoInternalFoodOrderingActionMetadataUnavailabilityReason.UNKNOWN_REASON:
            return unknown_reason()
        if self is LocalsearchProtoInternalFoodOrderingActionMetadataUnavailabilityReason.NOT_INTEGRATED_WITH_FOPA:
            return not_integrated_with_fopa()
        if self is LocalsearchProtoInternalFoodOrderingActionMetadataUnavailabilityReason.OUT_OF_OPERATIONAL_HOURS:
            return out_of_operational_hours()
        if self is LocalsearchProtoInternalFoodOrderingActionMetadataUnavailabilityReason.OUT_OF_SERVICE_AREA:
            return out_of_service_area()
        if self is LocalsearchProtoInternalFoodOrderingActionMetadataUnavailabilityReason.PERMANENTLY_CLOSED:
            return permanently_closed()
        if self is LocalsearchProtoInternalFoodOrderingActionMetadataUnavailabilityReason.BLACKLISTED:
            return blacklisted()
        if self is LocalsearchProtoInternalFoodOrderingActionMetadataUnavailabilityReason.TEMPORARILY_CLOSED:
            return temporarily_closed()
