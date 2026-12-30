

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DeclarationPre2025CompletedAttributesEvidenceHeld(enum.StrEnum):
    """
    The type of evidence the lead provider holds on their platform to demonstrate the participant has met the retention criteria for the current milestone period.
    """

    TRAINING_EVENT_ATTENDED = "training-event-attended"
    SELF_STUDY_MATERIAL_COMPLETED = "self-study-material-completed"
    OTHER = "other"

    def visit(
        self,
        training_event_attended: typing.Callable[[], T_Result],
        self_study_material_completed: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DeclarationPre2025CompletedAttributesEvidenceHeld.TRAINING_EVENT_ATTENDED:
            return training_event_attended()
        if self is DeclarationPre2025CompletedAttributesEvidenceHeld.SELF_STUDY_MATERIAL_COMPLETED:
            return self_study_material_completed()
        if self is DeclarationPre2025CompletedAttributesEvidenceHeld.OTHER:
            return other()
