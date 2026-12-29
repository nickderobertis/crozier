

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiPosixAccountAccountNamespace(enum.StrEnum):
    """
    Value indicates the uniqueness namespace that applies to the POSIX information. The value is included in all POSIX account uniqueness indices. The indexing prevents two accounts within the same customer from having the same username. Namespacing allows Windows and Linux users to share the same username.
    """

    LINUX_GSUITE = "LINUX_GSUITE"
    LINUX_CONSUMER = "LINUX_CONSUMER"
    WINDOWS_GSUITE = "WINDOWS_GSUITE"
    WINDOWS_CONSUMER = "WINDOWS_CONSUMER"

    def visit(
        self,
        linux_gsuite: typing.Callable[[], T_Result],
        linux_consumer: typing.Callable[[], T_Result],
        windows_gsuite: typing.Callable[[], T_Result],
        windows_consumer: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiPosixAccountAccountNamespace.LINUX_GSUITE:
            return linux_gsuite()
        if self is AppsPeopleOzExternalMergedpeopleapiPosixAccountAccountNamespace.LINUX_CONSUMER:
            return linux_consumer()
        if self is AppsPeopleOzExternalMergedpeopleapiPosixAccountAccountNamespace.WINDOWS_GSUITE:
            return windows_gsuite()
        if self is AppsPeopleOzExternalMergedpeopleapiPosixAccountAccountNamespace.WINDOWS_CONSUMER:
            return windows_consumer()
