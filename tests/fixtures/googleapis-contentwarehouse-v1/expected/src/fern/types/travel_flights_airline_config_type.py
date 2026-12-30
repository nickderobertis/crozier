

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TravelFlightsAirlineConfigType(enum.StrEnum):
    SCHEDULED_PASSENGER = "SCHEDULED_PASSENGER"
    NON_SCHEDULED_PASSENGER = "NON_SCHEDULED_PASSENGER"
    SCHEDULED_CARGO = "SCHEDULED_CARGO"
    NON_SCHEDULED_CARGO = "NON_SCHEDULED_CARGO"
    NON_AIRLINE_LOAD_DEVICE = "NON_AIRLINE_LOAD_DEVICE"
    CRS = "CRS"
    SCHEDULED_PASSENGER_CARGO = "SCHEDULED_PASSENGER_CARGO"
    NON_SCHEDULED_PASSENGER_CARGO = "NON_SCHEDULED_PASSENGER_CARGO"
    RAILWAY = "RAILWAY"
    AIRLINE_PREFIX = "AIRLINE_PREFIX"
    UNRECOGNIZED = "UNRECOGNIZED"

    def visit(
        self,
        scheduled_passenger: typing.Callable[[], T_Result],
        non_scheduled_passenger: typing.Callable[[], T_Result],
        scheduled_cargo: typing.Callable[[], T_Result],
        non_scheduled_cargo: typing.Callable[[], T_Result],
        non_airline_load_device: typing.Callable[[], T_Result],
        crs: typing.Callable[[], T_Result],
        scheduled_passenger_cargo: typing.Callable[[], T_Result],
        non_scheduled_passenger_cargo: typing.Callable[[], T_Result],
        railway: typing.Callable[[], T_Result],
        airline_prefix: typing.Callable[[], T_Result],
        unrecognized: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TravelFlightsAirlineConfigType.SCHEDULED_PASSENGER:
            return scheduled_passenger()
        if self is TravelFlightsAirlineConfigType.NON_SCHEDULED_PASSENGER:
            return non_scheduled_passenger()
        if self is TravelFlightsAirlineConfigType.SCHEDULED_CARGO:
            return scheduled_cargo()
        if self is TravelFlightsAirlineConfigType.NON_SCHEDULED_CARGO:
            return non_scheduled_cargo()
        if self is TravelFlightsAirlineConfigType.NON_AIRLINE_LOAD_DEVICE:
            return non_airline_load_device()
        if self is TravelFlightsAirlineConfigType.CRS:
            return crs()
        if self is TravelFlightsAirlineConfigType.SCHEDULED_PASSENGER_CARGO:
            return scheduled_passenger_cargo()
        if self is TravelFlightsAirlineConfigType.NON_SCHEDULED_PASSENGER_CARGO:
            return non_scheduled_passenger_cargo()
        if self is TravelFlightsAirlineConfigType.RAILWAY:
            return railway()
        if self is TravelFlightsAirlineConfigType.AIRLINE_PREFIX:
            return airline_prefix()
        if self is TravelFlightsAirlineConfigType.UNRECOGNIZED:
            return unrecognized()
