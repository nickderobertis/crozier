

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SharedEstimateBasis(enum.StrEnum):
    LAUNCH_RATES_REPORTED_USAGE = "launch_rates_reported_usage"
    CORRECTED_RATES_REPORTED_USAGE = "corrected_rates_reported_usage"
    EFFECTIVE_RATES_REPORTED_USAGE = "effective_rates_reported_usage"

    def visit(
        self,
        launch_rates_reported_usage: typing.Callable[[], T_Result],
        corrected_rates_reported_usage: typing.Callable[[], T_Result],
        effective_rates_reported_usage: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SharedEstimateBasis.LAUNCH_RATES_REPORTED_USAGE:
            return launch_rates_reported_usage()
        if self is SharedEstimateBasis.CORRECTED_RATES_REPORTED_USAGE:
            return corrected_rates_reported_usage()
        if self is SharedEstimateBasis.EFFECTIVE_RATES_REPORTED_USAGE:
            return effective_rates_reported_usage()
