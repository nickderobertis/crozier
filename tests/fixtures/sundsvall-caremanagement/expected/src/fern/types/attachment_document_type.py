

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AttachmentDocumentType(enum.StrEnum):
    """
    What kind of document this is: APPLICATION (citizen's application files), CONVERSATION (sent in a message thread), GENERATED (a consolidated PDF produced by the platform), ERRAND (uploaded directly to the errand), CASE_DATA (a case-data document for the errand), DECISION (a decision document for the errand) or MESSAGE_HISTORY (the archived conversation PDF for a closed errand)
    """

    APPLICATION = "APPLICATION"
    CONVERSATION = "CONVERSATION"
    GENERATED = "GENERATED"
    ERRAND = "ERRAND"
    CASE_DATA = "CASE_DATA"
    DECISION = "DECISION"
    MESSAGE_HISTORY = "MESSAGE_HISTORY"

    def visit(
        self,
        application: typing.Callable[[], T_Result],
        conversation: typing.Callable[[], T_Result],
        generated: typing.Callable[[], T_Result],
        errand: typing.Callable[[], T_Result],
        case_data: typing.Callable[[], T_Result],
        decision: typing.Callable[[], T_Result],
        message_history: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AttachmentDocumentType.APPLICATION:
            return application()
        if self is AttachmentDocumentType.CONVERSATION:
            return conversation()
        if self is AttachmentDocumentType.GENERATED:
            return generated()
        if self is AttachmentDocumentType.ERRAND:
            return errand()
        if self is AttachmentDocumentType.CASE_DATA:
            return case_data()
        if self is AttachmentDocumentType.DECISION:
            return decision()
        if self is AttachmentDocumentType.MESSAGE_HISTORY:
            return message_history()
