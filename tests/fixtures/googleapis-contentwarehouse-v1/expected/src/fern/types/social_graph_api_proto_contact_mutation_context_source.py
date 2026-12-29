

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SocialGraphApiProtoContactMutationContextSource(enum.StrEnum):
    """
    The source of a mutate should provide all needed information a user should know, and should be enough information for the front end to generate a proper human readable string to describe the mutate to the user.
    """

    UNKNOWN_SOURCE = "UNKNOWN_SOURCE"
    CONTACT_MERGE = "CONTACT_MERGE"
    WEB_CONTACTS = "WEB_CONTACTS"
    CONTACTS_COMPANION = "CONTACTS_COMPANION"
    HEALER_DUPLICATES = "HEALER_DUPLICATES"
    HEALER_OTHER_CONTACT = "HEALER_OTHER_CONTACT"
    HEALER_CONTACT_LIMIT = "HEALER_CONTACT_LIMIT"
    THIRD_PARTY = "THIRD_PARTY"
    ANDROID_FSA1 = "ANDROID_FSA1"
    ANDROID_FSA2 = "ANDROID_FSA2"
    GMAIL_WEB_CONTACTS = "GMAIL_WEB_CONTACTS"
    CARBON_IMPORT_CONTACTS = "CARBON_IMPORT_CONTACTS"
    IOS = "IOS"
    MAC_OS_X = "MAC_OS_X"
    WINDOWS_PC = "WINDOWS_PC"
    WINDOWS_PHONE = "WINDOWS_PHONE"
    JUNK_EMAIL_CLEANUP = "JUNK_EMAIL_CLEANUP"
    INTERNAL_TESTING = "INTERNAL_TESTING"
    ONE_PICK = "ONE_PICK"
    ASSISTANT_SMART_DEVICE_MANAGEMENT_API = "ASSISTANT_SMART_DEVICE_MANAGEMENT_API"

    def visit(
        self,
        unknown_source: typing.Callable[[], T_Result],
        contact_merge: typing.Callable[[], T_Result],
        web_contacts: typing.Callable[[], T_Result],
        contacts_companion: typing.Callable[[], T_Result],
        healer_duplicates: typing.Callable[[], T_Result],
        healer_other_contact: typing.Callable[[], T_Result],
        healer_contact_limit: typing.Callable[[], T_Result],
        third_party: typing.Callable[[], T_Result],
        android_fsa1: typing.Callable[[], T_Result],
        android_fsa2: typing.Callable[[], T_Result],
        gmail_web_contacts: typing.Callable[[], T_Result],
        carbon_import_contacts: typing.Callable[[], T_Result],
        ios: typing.Callable[[], T_Result],
        mac_os_x: typing.Callable[[], T_Result],
        windows_pc: typing.Callable[[], T_Result],
        windows_phone: typing.Callable[[], T_Result],
        junk_email_cleanup: typing.Callable[[], T_Result],
        internal_testing: typing.Callable[[], T_Result],
        one_pick: typing.Callable[[], T_Result],
        assistant_smart_device_management_api: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SocialGraphApiProtoContactMutationContextSource.UNKNOWN_SOURCE:
            return unknown_source()
        if self is SocialGraphApiProtoContactMutationContextSource.CONTACT_MERGE:
            return contact_merge()
        if self is SocialGraphApiProtoContactMutationContextSource.WEB_CONTACTS:
            return web_contacts()
        if self is SocialGraphApiProtoContactMutationContextSource.CONTACTS_COMPANION:
            return contacts_companion()
        if self is SocialGraphApiProtoContactMutationContextSource.HEALER_DUPLICATES:
            return healer_duplicates()
        if self is SocialGraphApiProtoContactMutationContextSource.HEALER_OTHER_CONTACT:
            return healer_other_contact()
        if self is SocialGraphApiProtoContactMutationContextSource.HEALER_CONTACT_LIMIT:
            return healer_contact_limit()
        if self is SocialGraphApiProtoContactMutationContextSource.THIRD_PARTY:
            return third_party()
        if self is SocialGraphApiProtoContactMutationContextSource.ANDROID_FSA1:
            return android_fsa1()
        if self is SocialGraphApiProtoContactMutationContextSource.ANDROID_FSA2:
            return android_fsa2()
        if self is SocialGraphApiProtoContactMutationContextSource.GMAIL_WEB_CONTACTS:
            return gmail_web_contacts()
        if self is SocialGraphApiProtoContactMutationContextSource.CARBON_IMPORT_CONTACTS:
            return carbon_import_contacts()
        if self is SocialGraphApiProtoContactMutationContextSource.IOS:
            return ios()
        if self is SocialGraphApiProtoContactMutationContextSource.MAC_OS_X:
            return mac_os_x()
        if self is SocialGraphApiProtoContactMutationContextSource.WINDOWS_PC:
            return windows_pc()
        if self is SocialGraphApiProtoContactMutationContextSource.WINDOWS_PHONE:
            return windows_phone()
        if self is SocialGraphApiProtoContactMutationContextSource.JUNK_EMAIL_CLEANUP:
            return junk_email_cleanup()
        if self is SocialGraphApiProtoContactMutationContextSource.INTERNAL_TESTING:
            return internal_testing()
        if self is SocialGraphApiProtoContactMutationContextSource.ONE_PICK:
            return one_pick()
        if self is SocialGraphApiProtoContactMutationContextSource.ASSISTANT_SMART_DEVICE_MANAGEMENT_API:
            return assistant_smart_device_management_api()
