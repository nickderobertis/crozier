

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiSoftwareCapabilitiesOperatingSystem(enum.StrEnum):
    """
    The operating system of the device.
    """

    OS_TYPE_UNKNOWN = "OS_TYPE_UNKNOWN"
    OS_TYPE_ANDROID = "OS_TYPE_ANDROID"
    OS_TYPE_CAST = "OS_TYPE_CAST"
    OS_TYPE_FUCHSIA = "OS_TYPE_FUCHSIA"
    OS_TYPE_LINUX = "OS_TYPE_LINUX"

    def visit(
        self,
        os_type_unknown: typing.Callable[[], T_Result],
        os_type_android: typing.Callable[[], T_Result],
        os_type_cast: typing.Callable[[], T_Result],
        os_type_fuchsia: typing.Callable[[], T_Result],
        os_type_linux: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiSoftwareCapabilitiesOperatingSystem.OS_TYPE_UNKNOWN:
            return os_type_unknown()
        if self is AssistantApiSoftwareCapabilitiesOperatingSystem.OS_TYPE_ANDROID:
            return os_type_android()
        if self is AssistantApiSoftwareCapabilitiesOperatingSystem.OS_TYPE_CAST:
            return os_type_cast()
        if self is AssistantApiSoftwareCapabilitiesOperatingSystem.OS_TYPE_FUCHSIA:
            return os_type_fuchsia()
        if self is AssistantApiSoftwareCapabilitiesOperatingSystem.OS_TYPE_LINUX:
            return os_type_linux()
