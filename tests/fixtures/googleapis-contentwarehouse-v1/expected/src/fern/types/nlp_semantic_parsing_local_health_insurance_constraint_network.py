

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingLocalHealthInsuranceConstraintNetwork(enum.StrEnum):
    UNKNOWN_HEALTH_INSURANCE = "UNKNOWN_HEALTH_INSURANCE"
    ACCEPTS_MEDICARE = "ACCEPTS_MEDICARE"
    ACCEPTS_MEDICAID = "ACCEPTS_MEDICAID"

    def visit(
        self,
        unknown_health_insurance: typing.Callable[[], T_Result],
        accepts_medicare: typing.Callable[[], T_Result],
        accepts_medicaid: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingLocalHealthInsuranceConstraintNetwork.UNKNOWN_HEALTH_INSURANCE:
            return unknown_health_insurance()
        if self is NlpSemanticParsingLocalHealthInsuranceConstraintNetwork.ACCEPTS_MEDICARE:
            return accepts_medicare()
        if self is NlpSemanticParsingLocalHealthInsuranceConstraintNetwork.ACCEPTS_MEDICAID:
            return accepts_medicaid()
