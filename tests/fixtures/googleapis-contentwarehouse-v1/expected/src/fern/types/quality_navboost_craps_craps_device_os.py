

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QualityNavboostCrapsCrapsDeviceOs(enum.StrEnum):
    DEVICE_OS_UNKNOWN = "DEVICE_OS_UNKNOWN"
    DEVICE_OS_OTHER = "DEVICE_OS_OTHER"
    DEVICE_OS_WINDOWS = "DEVICE_OS_WINDOWS"
    DEVICE_OS_OSX = "DEVICE_OS_OSX"
    DEVICE_OS_LINUX = "DEVICE_OS_LINUX"
    DEVICE_OS_ANDROID = "DEVICE_OS_ANDROID"
    DEVICE_OS_IOS = "DEVICE_OS_IOS"

    def visit(
        self,
        device_os_unknown: typing.Callable[[], T_Result],
        device_os_other: typing.Callable[[], T_Result],
        device_os_windows: typing.Callable[[], T_Result],
        device_os_osx: typing.Callable[[], T_Result],
        device_os_linux: typing.Callable[[], T_Result],
        device_os_android: typing.Callable[[], T_Result],
        device_os_ios: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is QualityNavboostCrapsCrapsDeviceOs.DEVICE_OS_UNKNOWN:
            return device_os_unknown()
        if self is QualityNavboostCrapsCrapsDeviceOs.DEVICE_OS_OTHER:
            return device_os_other()
        if self is QualityNavboostCrapsCrapsDeviceOs.DEVICE_OS_WINDOWS:
            return device_os_windows()
        if self is QualityNavboostCrapsCrapsDeviceOs.DEVICE_OS_OSX:
            return device_os_osx()
        if self is QualityNavboostCrapsCrapsDeviceOs.DEVICE_OS_LINUX:
            return device_os_linux()
        if self is QualityNavboostCrapsCrapsDeviceOs.DEVICE_OS_ANDROID:
            return device_os_android()
        if self is QualityNavboostCrapsCrapsDeviceOs.DEVICE_OS_IOS:
            return device_os_ios()
