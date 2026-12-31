

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ReadAttachmentsRequestDocumentType(enum.StrEnum):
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
        if self is ReadAttachmentsRequestDocumentType.APPLICATION:
            return application()
        if self is ReadAttachmentsRequestDocumentType.CONVERSATION:
            return conversation()
        if self is ReadAttachmentsRequestDocumentType.GENERATED:
            return generated()
        if self is ReadAttachmentsRequestDocumentType.ERRAND:
            return errand()
        if self is ReadAttachmentsRequestDocumentType.CASE_DATA:
            return case_data()
        if self is ReadAttachmentsRequestDocumentType.DECISION:
            return decision()
        if self is ReadAttachmentsRequestDocumentType.MESSAGE_HISTORY:
            return message_history()
