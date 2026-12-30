

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingModelsDeviceDeviceType(enum.StrEnum):
    """
    The type of the device (phone, tablet, watch, etc).
    """

    UNKNOWN = "UNKNOWN"
    PHONE = "PHONE"
    TABLET = "TABLET"
    WATCH = "WATCH"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        phone: typing.Callable[[], T_Result],
        tablet: typing.Callable[[], T_Result],
        watch: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingModelsDeviceDeviceType.UNKNOWN:
            return unknown()
        if self is NlpSemanticParsingModelsDeviceDeviceType.PHONE:
            return phone()
        if self is NlpSemanticParsingModelsDeviceDeviceType.TABLET:
            return tablet()
        if self is NlpSemanticParsingModelsDeviceDeviceType.WATCH:
            return watch()
