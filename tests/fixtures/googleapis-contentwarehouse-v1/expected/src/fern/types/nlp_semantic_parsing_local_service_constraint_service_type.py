

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingLocalServiceConstraintServiceType(enum.StrEnum):
    SERVICE_TYPE_UNSPECIFIED = "SERVICE_TYPE_UNSPECIFIED"
    ACCESS = "ACCESS"
    BRUNCH = "BRUNCH"
    DELIVERY = "DELIVERY"
    DRIVE_THROUGH = "DRIVE_THROUGH"
    KITCHEN = "KITCHEN"
    HAPPY_HOUR = "HAPPY_HOUR"
    PICKUP = "PICKUP"
    SENIOR_ONLY = "SENIOR_ONLY"
    TAKEOUT = "TAKEOUT"

    def visit(
        self,
        service_type_unspecified: typing.Callable[[], T_Result],
        access: typing.Callable[[], T_Result],
        brunch: typing.Callable[[], T_Result],
        delivery: typing.Callable[[], T_Result],
        drive_through: typing.Callable[[], T_Result],
        kitchen: typing.Callable[[], T_Result],
        happy_hour: typing.Callable[[], T_Result],
        pickup: typing.Callable[[], T_Result],
        senior_only: typing.Callable[[], T_Result],
        takeout: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingLocalServiceConstraintServiceType.SERVICE_TYPE_UNSPECIFIED:
            return service_type_unspecified()
        if self is NlpSemanticParsingLocalServiceConstraintServiceType.ACCESS:
            return access()
        if self is NlpSemanticParsingLocalServiceConstraintServiceType.BRUNCH:
            return brunch()
        if self is NlpSemanticParsingLocalServiceConstraintServiceType.DELIVERY:
            return delivery()
        if self is NlpSemanticParsingLocalServiceConstraintServiceType.DRIVE_THROUGH:
            return drive_through()
        if self is NlpSemanticParsingLocalServiceConstraintServiceType.KITCHEN:
            return kitchen()
        if self is NlpSemanticParsingLocalServiceConstraintServiceType.HAPPY_HOUR:
            return happy_hour()
        if self is NlpSemanticParsingLocalServiceConstraintServiceType.PICKUP:
            return pickup()
        if self is NlpSemanticParsingLocalServiceConstraintServiceType.SENIOR_ONLY:
            return senior_only()
        if self is NlpSemanticParsingLocalServiceConstraintServiceType.TAKEOUT:
            return takeout()
