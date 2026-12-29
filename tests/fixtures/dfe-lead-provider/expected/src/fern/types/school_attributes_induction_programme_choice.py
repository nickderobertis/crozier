

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SchoolAttributesInductionProgrammeChoice(enum.StrEnum):
    """
    The induction programme the school offers
    """

    SCHOOL_LED = "school_led"
    PROVIDER_LED = "provider_led"
    NOT_YET_KNOWN = "not_yet_known"

    def visit(
        self,
        school_led: typing.Callable[[], T_Result],
        provider_led: typing.Callable[[], T_Result],
        not_yet_known: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SchoolAttributesInductionProgrammeChoice.SCHOOL_LED:
            return school_led()
        if self is SchoolAttributesInductionProgrammeChoice.PROVIDER_LED:
            return provider_led()
        if self is SchoolAttributesInductionProgrammeChoice.NOT_YET_KNOWN:
            return not_yet_known()
