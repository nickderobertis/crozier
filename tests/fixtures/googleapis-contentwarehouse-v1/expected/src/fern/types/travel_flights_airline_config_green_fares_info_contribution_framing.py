

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TravelFlightsAirlineConfigGreenFaresInfoContributionFraming(enum.StrEnum):
    CONTRIBUTION_FRAMING_UNDEFINED = "CONTRIBUTION_FRAMING_UNDEFINED"
    SAF = "SAF"
    CARBON_COMPENSATION = "CARBON_COMPENSATION"

    def visit(
        self,
        contribution_framing_undefined: typing.Callable[[], T_Result],
        saf: typing.Callable[[], T_Result],
        carbon_compensation: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TravelFlightsAirlineConfigGreenFaresInfoContributionFraming.CONTRIBUTION_FRAMING_UNDEFINED:
            return contribution_framing_undefined()
        if self is TravelFlightsAirlineConfigGreenFaresInfoContributionFraming.SAF:
            return saf()
        if self is TravelFlightsAirlineConfigGreenFaresInfoContributionFraming.CARBON_COMPENSATION:
            return carbon_compensation()
