

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiMessageCapabilitiesSupportedRecipientTypesItem(enum.StrEnum):
    UNSPECIFIED_ENDPOINT = "UNSPECIFIED_ENDPOINT"
    PHONE_NUMBER = "PHONE_NUMBER"
    EMAIL_ADDRESS = "EMAIL_ADDRESS"
    APP_UNIQUE_ID = "APP_UNIQUE_ID"
    EMERGENCY_PHONE_NUMBER = "EMERGENCY_PHONE_NUMBER"
    VOICEMAIL = "VOICEMAIL"

    def visit(
        self,
        unspecified_endpoint: typing.Callable[[], T_Result],
        phone_number: typing.Callable[[], T_Result],
        email_address: typing.Callable[[], T_Result],
        app_unique_id: typing.Callable[[], T_Result],
        emergency_phone_number: typing.Callable[[], T_Result],
        voicemail: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiMessageCapabilitiesSupportedRecipientTypesItem.UNSPECIFIED_ENDPOINT:
            return unspecified_endpoint()
        if self is AssistantApiMessageCapabilitiesSupportedRecipientTypesItem.PHONE_NUMBER:
            return phone_number()
        if self is AssistantApiMessageCapabilitiesSupportedRecipientTypesItem.EMAIL_ADDRESS:
            return email_address()
        if self is AssistantApiMessageCapabilitiesSupportedRecipientTypesItem.APP_UNIQUE_ID:
            return app_unique_id()
        if self is AssistantApiMessageCapabilitiesSupportedRecipientTypesItem.EMERGENCY_PHONE_NUMBER:
            return emergency_phone_number()
        if self is AssistantApiMessageCapabilitiesSupportedRecipientTypesItem.VOICEMAIL:
            return voicemail()
