

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiInAppNotificationTargetOriginatingFieldFieldType(enum.StrEnum):
    UNKNOWN_FIELD_TYPE = "UNKNOWN_FIELD_TYPE"
    PHONE = "PHONE"
    EMAIL = "EMAIL"

    def visit(
        self,
        unknown_field_type: typing.Callable[[], T_Result],
        phone: typing.Callable[[], T_Result],
        email: typing.Callable[[], T_Result],
    ) -> T_Result:
        if (
            self
            is AppsPeopleOzExternalMergedpeopleapiInAppNotificationTargetOriginatingFieldFieldType.UNKNOWN_FIELD_TYPE
        ):
            return unknown_field_type()
        if self is AppsPeopleOzExternalMergedpeopleapiInAppNotificationTargetOriginatingFieldFieldType.PHONE:
            return phone()
        if self is AppsPeopleOzExternalMergedpeopleapiInAppNotificationTargetOriginatingFieldFieldType.EMAIL:
            return email()
