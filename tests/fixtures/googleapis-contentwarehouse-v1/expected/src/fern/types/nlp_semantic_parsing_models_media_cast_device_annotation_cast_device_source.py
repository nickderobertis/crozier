

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingModelsMediaCastDeviceAnnotationCastDeviceSource(enum.StrEnum):
    COMMON_DEVICE_NAME = "COMMON_DEVICE_NAME"
    PERSONAL_DEVICE = "PERSONAL_DEVICE"
    DEVICE_TYPE = "DEVICE_TYPE"

    def visit(
        self,
        common_device_name: typing.Callable[[], T_Result],
        personal_device: typing.Callable[[], T_Result],
        device_type: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingModelsMediaCastDeviceAnnotationCastDeviceSource.COMMON_DEVICE_NAME:
            return common_device_name()
        if self is NlpSemanticParsingModelsMediaCastDeviceAnnotationCastDeviceSource.PERSONAL_DEVICE:
            return personal_device()
        if self is NlpSemanticParsingModelsMediaCastDeviceAnnotationCastDeviceSource.DEVICE_TYPE:
            return device_type()
