

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantLogsDeviceAnnotationLogType(enum.StrEnum):
    """
    The annotation type mentioned in the query.
    """

    NO_DEVICE_ANNOTATION = "NO_DEVICE_ANNOTATION"
    DEVICE_ID_ANNOTATION = "DEVICE_ID_ANNOTATION"
    DEVICE_TYPE_ANNOTATION = "DEVICE_TYPE_ANNOTATION"
    DEVICE_TEXT_ANNOTATION = "DEVICE_TEXT_ANNOTATION"

    def visit(
        self,
        no_device_annotation: typing.Callable[[], T_Result],
        device_id_annotation: typing.Callable[[], T_Result],
        device_type_annotation: typing.Callable[[], T_Result],
        device_text_annotation: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantLogsDeviceAnnotationLogType.NO_DEVICE_ANNOTATION:
            return no_device_annotation()
        if self is AssistantLogsDeviceAnnotationLogType.DEVICE_ID_ANNOTATION:
            return device_id_annotation()
        if self is AssistantLogsDeviceAnnotationLogType.DEVICE_TYPE_ANNOTATION:
            return device_type_annotation()
        if self is AssistantLogsDeviceAnnotationLogType.DEVICE_TEXT_ANNOTATION:
            return device_text_annotation()
