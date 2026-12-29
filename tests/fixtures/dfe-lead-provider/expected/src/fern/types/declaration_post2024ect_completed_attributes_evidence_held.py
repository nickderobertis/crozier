

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DeclarationPost2024EctCompletedAttributesEvidenceHeld(enum.StrEnum):
    """
    The type of evidence the lead provider holds on their platform to demonstrate the participant has met the retention criteria for the current milestone period.
    """

    SEVENTY_FIVE_PERCENT_ENGAGEMENT_MET = "75-percent-engagement-met"
    SEVENTY_FIVE_PERCENT_ENGAGEMENT_MET_REDUCED_INDUCTION = "75-percent-engagement-met-reduced-induction"
    ONE_TERM_INDUCTION = "one-term-induction"

    def visit(
        self,
        seventy_five_percent_engagement_met: typing.Callable[[], T_Result],
        seventy_five_percent_engagement_met_reduced_induction: typing.Callable[[], T_Result],
        one_term_induction: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DeclarationPost2024EctCompletedAttributesEvidenceHeld.SEVENTY_FIVE_PERCENT_ENGAGEMENT_MET:
            return seventy_five_percent_engagement_met()
        if (
            self
            is DeclarationPost2024EctCompletedAttributesEvidenceHeld.SEVENTY_FIVE_PERCENT_ENGAGEMENT_MET_REDUCED_INDUCTION
        ):
            return seventy_five_percent_engagement_met_reduced_induction()
        if self is DeclarationPost2024EctCompletedAttributesEvidenceHeld.ONE_TERM_INDUCTION:
            return one_term_induction()
