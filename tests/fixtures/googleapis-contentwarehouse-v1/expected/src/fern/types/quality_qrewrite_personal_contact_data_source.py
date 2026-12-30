

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QualityQrewritePersonalContactDataSource(enum.StrEnum):
    """
    LINT.ThenChange(//depot/google3/assistant/verticals/communication/\\ fulfillment/proto/contact_logging_enums.proto, //depot/google3/assistant/api/dialog_state/values/person.proto, //depot/google3/assistant/context/proto/person.proto) Data source of the contact data.
    """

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
        if self is QualityQrewritePersonalContactDataSource.FOCUS_CONTACT:
            return focus_contact()
        if self is QualityQrewritePersonalContactDataSource.DEVICE_CONTACT:
            return device_contact()
        if self is QualityQrewritePersonalContactDataSource.GMAIL_INFERENCE:
            return gmail_inference()
        if self is QualityQrewritePersonalContactDataSource.S3DECORATOR:
            return s3decorator()
        if self is QualityQrewritePersonalContactDataSource.RELATIONSHIP:
            return relationship()
        if self is QualityQrewritePersonalContactDataSource.VANITY:
            return vanity()
        if self is QualityQrewritePersonalContactDataSource.SIGNED_OUT_DEVICE:
            return signed_out_device()
        if self is QualityQrewritePersonalContactDataSource.SHARED_CONTACT:
            return shared_contact()
        if self is QualityQrewritePersonalContactDataSource.FAMILY_MEMBER:
            return family_member()
        if self is QualityQrewritePersonalContactDataSource.SHARED_DEVICE_USER:
            return shared_device_user()
        if self is QualityQrewritePersonalContactDataSource.ON_DEVICE_CONTACT_LOOKUP:
            return on_device_contact_lookup()
        if self is QualityQrewritePersonalContactDataSource.APP_SEARCH_CONTACT:
            return app_search_contact()
