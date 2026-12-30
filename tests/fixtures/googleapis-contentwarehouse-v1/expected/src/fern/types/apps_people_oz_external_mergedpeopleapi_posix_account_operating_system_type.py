

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiPosixAccountOperatingSystemType(enum.StrEnum):
    """
    Value indicates whether to use Linux or Windows specific validation logic during PosixAccount mutation.
    """

    OPERATING_SYSTEM_TYPE_UNSPECIFIED = "OPERATING_SYSTEM_TYPE_UNSPECIFIED"
    LINUX = "LINUX"
    WINDOWS = "WINDOWS"

    def visit(
        self,
        operating_system_type_unspecified: typing.Callable[[], T_Result],
        linux: typing.Callable[[], T_Result],
        windows: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiPosixAccountOperatingSystemType.OPERATING_SYSTEM_TYPE_UNSPECIFIED:
            return operating_system_type_unspecified()
        if self is AppsPeopleOzExternalMergedpeopleapiPosixAccountOperatingSystemType.LINUX:
            return linux()
        if self is AppsPeopleOzExternalMergedpeopleapiPosixAccountOperatingSystemType.WINDOWS:
            return windows()
