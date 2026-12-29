

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleCloudMlV1StudyConfigParameterSpecScaleType(enum.StrEnum):
    """
    How the parameter should be scaled. Leave unset for categorical parameters.
    """

    SCALE_TYPE_UNSPECIFIED = "SCALE_TYPE_UNSPECIFIED"
    UNIT_LINEAR_SCALE = "UNIT_LINEAR_SCALE"
    UNIT_LOG_SCALE = "UNIT_LOG_SCALE"
    UNIT_REVERSE_LOG_SCALE = "UNIT_REVERSE_LOG_SCALE"

    def visit(
        self,
        scale_type_unspecified: typing.Callable[[], T_Result],
        unit_linear_scale: typing.Callable[[], T_Result],
        unit_log_scale: typing.Callable[[], T_Result],
        unit_reverse_log_scale: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleCloudMlV1StudyConfigParameterSpecScaleType.SCALE_TYPE_UNSPECIFIED:
            return scale_type_unspecified()
        if self is GoogleCloudMlV1StudyConfigParameterSpecScaleType.UNIT_LINEAR_SCALE:
            return unit_linear_scale()
        if self is GoogleCloudMlV1StudyConfigParameterSpecScaleType.UNIT_LOG_SCALE:
            return unit_log_scale()
        if self is GoogleCloudMlV1StudyConfigParameterSpecScaleType.UNIT_REVERSE_LOG_SCALE:
            return unit_reverse_log_scale()
