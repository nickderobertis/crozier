

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreParkingRestrictionProtoServiceTypeItem(enum.StrEnum):
    SERVICE_ALL = "SERVICE_ALL"
    SERVICE_GENERAL_DRIVER = "SERVICE_GENERAL_DRIVER"
    SERVICE_RIDESHARE = "SERVICE_RIDESHARE"
    SERVICE_TAXI = "SERVICE_TAXI"
    SERVICE_COMMERCIAL = "SERVICE_COMMERCIAL"

    def visit(
        self,
        service_all: typing.Callable[[], T_Result],
        service_general_driver: typing.Callable[[], T_Result],
        service_rideshare: typing.Callable[[], T_Result],
        service_taxi: typing.Callable[[], T_Result],
        service_commercial: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreParkingRestrictionProtoServiceTypeItem.SERVICE_ALL:
            return service_all()
        if self is GeostoreParkingRestrictionProtoServiceTypeItem.SERVICE_GENERAL_DRIVER:
            return service_general_driver()
        if self is GeostoreParkingRestrictionProtoServiceTypeItem.SERVICE_RIDESHARE:
            return service_rideshare()
        if self is GeostoreParkingRestrictionProtoServiceTypeItem.SERVICE_TAXI:
            return service_taxi()
        if self is GeostoreParkingRestrictionProtoServiceTypeItem.SERVICE_COMMERCIAL:
            return service_commercial()
