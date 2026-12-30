

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QualityDialogManagerReminderClientTypeType(enum.StrEnum):
    UNSPECIFIED = "UNSPECIFIED"
    ASSISTANT = "ASSISTANT"
    FORESIGHT = "FORESIGHT"
    FORESIGHT_TAP_TO_PAYLOAD = "FORESIGHT_TAP_TO_PAYLOAD"
    NBA_ALL_STAR_VOTING = "NBA_ALL_STAR_VOTING"
    FORESIGHT_LONG_ANSWER = "FORESIGHT_LONG_ANSWER"
    FORESIGHT_WHEN_IS = "FORESIGHT_WHEN_IS"
    FORESIGHT_PORKY_PIG = "FORESIGHT_PORKY_PIG"
    NOTES_AND_LISTS_SUGGESTION_CHIP = "NOTES_AND_LISTS_SUGGESTION_CHIP"
    FAMILY_NOTES = "FAMILY_NOTES"
    PEOPLE_INTELLIGENCE = "PEOPLE_INTELLIGENCE"

    def visit(
        self,
        unspecified: typing.Callable[[], T_Result],
        assistant: typing.Callable[[], T_Result],
        foresight: typing.Callable[[], T_Result],
        foresight_tap_to_payload: typing.Callable[[], T_Result],
        nba_all_star_voting: typing.Callable[[], T_Result],
        foresight_long_answer: typing.Callable[[], T_Result],
        foresight_when_is: typing.Callable[[], T_Result],
        foresight_porky_pig: typing.Callable[[], T_Result],
        notes_and_lists_suggestion_chip: typing.Callable[[], T_Result],
        family_notes: typing.Callable[[], T_Result],
        people_intelligence: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is QualityDialogManagerReminderClientTypeType.UNSPECIFIED:
            return unspecified()
        if self is QualityDialogManagerReminderClientTypeType.ASSISTANT:
            return assistant()
        if self is QualityDialogManagerReminderClientTypeType.FORESIGHT:
            return foresight()
        if self is QualityDialogManagerReminderClientTypeType.FORESIGHT_TAP_TO_PAYLOAD:
            return foresight_tap_to_payload()
        if self is QualityDialogManagerReminderClientTypeType.NBA_ALL_STAR_VOTING:
            return nba_all_star_voting()
        if self is QualityDialogManagerReminderClientTypeType.FORESIGHT_LONG_ANSWER:
            return foresight_long_answer()
        if self is QualityDialogManagerReminderClientTypeType.FORESIGHT_WHEN_IS:
            return foresight_when_is()
        if self is QualityDialogManagerReminderClientTypeType.FORESIGHT_PORKY_PIG:
            return foresight_porky_pig()
        if self is QualityDialogManagerReminderClientTypeType.NOTES_AND_LISTS_SUGGESTION_CHIP:
            return notes_and_lists_suggestion_chip()
        if self is QualityDialogManagerReminderClientTypeType.FAMILY_NOTES:
            return family_notes()
        if self is QualityDialogManagerReminderClientTypeType.PEOPLE_INTELLIGENCE:
            return people_intelligence()
