

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DeclarationCreateAttributesEvidenceHeld(enum.StrEnum):
    """
    The type of evidence the lead provider holds on their platform to demonstrate the participant has met the retention criteria for the current milestone period. For retained-2 declarations, providers will need to confirm if the engagement threshold has been reached and only accept either the ‘75-percent-engagement-met’ or ‘75-percent-engagement-met-reduced-induction’ values.
    """

    TRAINING_EVENT_ATTENDED = "training-event-attended"
    SELF_STUDY_MATERIAL_COMPLETED = "self-study-material-completed"
    MATERIALS_ENGAGED_WITH_OFFLINE = "materials-engaged-with-offline"
    SEVENTY_FIVE_PERCENT_ENGAGEMENT_MET = "75-percent-engagement-met"
    SEVENTY_FIVE_PERCENT_ENGAGEMENT_MET_REDUCED_INDUCTION = "75-percent-engagement-met-reduced-induction"
    ONE_TERM_INDUCTION = "one-term-induction"
    OTHER = "other"

    def visit(
        self,
        training_event_attended: typing.Callable[[], T_Result],
        self_study_material_completed: typing.Callable[[], T_Result],
        materials_engaged_with_offline: typing.Callable[[], T_Result],
        seventy_five_percent_engagement_met: typing.Callable[[], T_Result],
        seventy_five_percent_engagement_met_reduced_induction: typing.Callable[[], T_Result],
        one_term_induction: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DeclarationCreateAttributesEvidenceHeld.TRAINING_EVENT_ATTENDED:
            return training_event_attended()
        if self is DeclarationCreateAttributesEvidenceHeld.SELF_STUDY_MATERIAL_COMPLETED:
            return self_study_material_completed()
        if self is DeclarationCreateAttributesEvidenceHeld.MATERIALS_ENGAGED_WITH_OFFLINE:
            return materials_engaged_with_offline()
        if self is DeclarationCreateAttributesEvidenceHeld.SEVENTY_FIVE_PERCENT_ENGAGEMENT_MET:
            return seventy_five_percent_engagement_met()
        if self is DeclarationCreateAttributesEvidenceHeld.SEVENTY_FIVE_PERCENT_ENGAGEMENT_MET_REDUCED_INDUCTION:
            return seventy_five_percent_engagement_met_reduced_induction()
        if self is DeclarationCreateAttributesEvidenceHeld.ONE_TERM_INDUCTION:
            return one_term_induction()
        if self is DeclarationCreateAttributesEvidenceHeld.OTHER:
            return other()
