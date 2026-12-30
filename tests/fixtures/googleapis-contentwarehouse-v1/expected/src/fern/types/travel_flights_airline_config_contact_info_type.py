

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TravelFlightsAirlineConfigContactInfoType(enum.StrEnum):
    PHONE_PRIMARY = "PHONE_PRIMARY"
    PHONE_TTY = "PHONE_TTY"

    def visit(self, phone_primary: typing.Callable[[], T_Result], phone_tty: typing.Callable[[], T_Result]) -> T_Result:
        if self is TravelFlightsAirlineConfigContactInfoType.PHONE_PRIMARY:
            return phone_primary()
        if self is TravelFlightsAirlineConfigContactInfoType.PHONE_TTY:
            return phone_tty()
