

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiPosixAccountAccountType(enum.StrEnum):
    """
    Value indicates whether the POSIX information is associated with a non-human entity and the validation logic to apply during PosixAccount mutation.
    """

    LINUX_USER_ACCOUNT = "LINUX_USER_ACCOUNT"
    LINUX_SERVICE_ACCOUNT = "LINUX_SERVICE_ACCOUNT"
    LINUX_EXTERNAL_USER = "LINUX_EXTERNAL_USER"
    WINDOWS_USER_ACCOUNT = "WINDOWS_USER_ACCOUNT"
    WINDOWS_SERVICE_ACCOUNT = "WINDOWS_SERVICE_ACCOUNT"
    WINDOWS_EXTERNAL_USER = "WINDOWS_EXTERNAL_USER"

    def visit(
        self,
        linux_user_account: typing.Callable[[], T_Result],
        linux_service_account: typing.Callable[[], T_Result],
        linux_external_user: typing.Callable[[], T_Result],
        windows_user_account: typing.Callable[[], T_Result],
        windows_service_account: typing.Callable[[], T_Result],
        windows_external_user: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiPosixAccountAccountType.LINUX_USER_ACCOUNT:
            return linux_user_account()
        if self is AppsPeopleOzExternalMergedpeopleapiPosixAccountAccountType.LINUX_SERVICE_ACCOUNT:
            return linux_service_account()
        if self is AppsPeopleOzExternalMergedpeopleapiPosixAccountAccountType.LINUX_EXTERNAL_USER:
            return linux_external_user()
        if self is AppsPeopleOzExternalMergedpeopleapiPosixAccountAccountType.WINDOWS_USER_ACCOUNT:
            return windows_user_account()
        if self is AppsPeopleOzExternalMergedpeopleapiPosixAccountAccountType.WINDOWS_SERVICE_ACCOUNT:
            return windows_service_account()
        if self is AppsPeopleOzExternalMergedpeopleapiPosixAccountAccountType.WINDOWS_EXTERNAL_USER:
            return windows_external_user()
