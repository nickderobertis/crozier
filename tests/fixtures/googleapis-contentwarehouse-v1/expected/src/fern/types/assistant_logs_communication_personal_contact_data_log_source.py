

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantLogsCommunicationPersonalContactDataLogSource(enum.StrEnum):
    """
    The contact source of a contact candidate.
    """

    UNKNOWN = "UNKNOWN"
    FOCUS_CONTACT = "FOCUS_CONTACT"
    DEVICE_CONTACT = "DEVICE_CONTACT"
    GMAIL_INFERENCE = "GMAIL_INFERENCE"
    S3DECORATOR = "S3_DECORATOR"
    RELATIONSHIP = "RELATIONSHIP"
    VANITY = "VANITY"
    SIGNED_OUT_DEVICE = "SIGNED_OUT_DEVICE"
    SHARED_CONTACT = "SHARED_CONTACT"
    FAMILY_MEMBER = "FAMILY_MEMBER"
    SHARED_DEVICE_USER = "SHARED_DEVICE_USER"
    ON_DEVICE_CONTACT_LOOKUP = "ON_DEVICE_CONTACT_LOOKUP"
    APP_SEARCH_CONTACT = "APP_SEARCH_CONTACT"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        focus_contact: typing.Callable[[], T_Result],
        device_contact: typing.Callable[[], T_Result],
        gmail_inference: typing.Callable[[], T_Result],
        s3decorator: typing.Callable[[], T_Result],
        relationship: typing.Callable[[], T_Result],
        vanity: typing.Callable[[], T_Result],
        signed_out_device: typing.Callable[[], T_Result],
        shared_contact: typing.Callable[[], T_Result],
        family_member: typing.Callable[[], T_Result],
        shared_device_user: typing.Callable[[], T_Result],
        on_device_contact_lookup: typing.Callable[[], T_Result],
        app_search_contact: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantLogsCommunicationPersonalContactDataLogSource.UNKNOWN:
            return unknown()
        if self is AssistantLogsCommunicationPersonalContactDataLogSource.FOCUS_CONTACT:
            return focus_contact()
        if self is AssistantLogsCommunicationPersonalContactDataLogSource.DEVICE_CONTACT:
            return device_contact()
        if self is AssistantLogsCommunicationPersonalContactDataLogSource.GMAIL_INFERENCE:
            return gmail_inference()
        if self is AssistantLogsCommunicationPersonalContactDataLogSource.S3DECORATOR:
            return s3decorator()
        if self is AssistantLogsCommunicationPersonalContactDataLogSource.RELATIONSHIP:
            return relationship()
        if self is AssistantLogsCommunicationPersonalContactDataLogSource.VANITY:
            return vanity()
        if self is AssistantLogsCommunicationPersonalContactDataLogSource.SIGNED_OUT_DEVICE:
            return signed_out_device()
        if self is AssistantLogsCommunicationPersonalContactDataLogSource.SHARED_CONTACT:
            return shared_contact()
        if self is AssistantLogsCommunicationPersonalContactDataLogSource.FAMILY_MEMBER:
            return family_member()
        if self is AssistantLogsCommunicationPersonalContactDataLogSource.SHARED_DEVICE_USER:
            return shared_device_user()
        if self is AssistantLogsCommunicationPersonalContactDataLogSource.ON_DEVICE_CONTACT_LOOKUP:
            return on_device_contact_lookup()
        if self is AssistantLogsCommunicationPersonalContactDataLogSource.APP_SEARCH_CONTACT:
            return app_search_contact()
