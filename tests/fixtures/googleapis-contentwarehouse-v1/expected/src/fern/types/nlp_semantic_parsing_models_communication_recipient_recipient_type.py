

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingModelsCommunicationRecipientRecipientType(enum.StrEnum):
    CONTACT = "CONTACT"
    BUSINESS = "BUSINESS"
    EMAIL_ADDRESS = "EMAIL_ADDRESS"
    PHONE_NUMBER = "PHONE_NUMBER"
    AMBIGUOUS = "AMBIGUOUS"
    CALENDAR_EVENT = "CALENDAR_EVENT"
    CALENDAR_EVENT_WRAPPER = "CALENDAR_EVENT_WRAPPER"

    def visit(
        self,
        contact: typing.Callable[[], T_Result],
        business: typing.Callable[[], T_Result],
        email_address: typing.Callable[[], T_Result],
        phone_number: typing.Callable[[], T_Result],
        ambiguous: typing.Callable[[], T_Result],
        calendar_event: typing.Callable[[], T_Result],
        calendar_event_wrapper: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingModelsCommunicationRecipientRecipientType.CONTACT:
            return contact()
        if self is NlpSemanticParsingModelsCommunicationRecipientRecipientType.BUSINESS:
            return business()
        if self is NlpSemanticParsingModelsCommunicationRecipientRecipientType.EMAIL_ADDRESS:
            return email_address()
        if self is NlpSemanticParsingModelsCommunicationRecipientRecipientType.PHONE_NUMBER:
            return phone_number()
        if self is NlpSemanticParsingModelsCommunicationRecipientRecipientType.AMBIGUOUS:
            return ambiguous()
        if self is NlpSemanticParsingModelsCommunicationRecipientRecipientType.CALENDAR_EVENT:
            return calendar_event()
        if self is NlpSemanticParsingModelsCommunicationRecipientRecipientType.CALENDAR_EVENT_WRAPPER:
            return calendar_event_wrapper()
