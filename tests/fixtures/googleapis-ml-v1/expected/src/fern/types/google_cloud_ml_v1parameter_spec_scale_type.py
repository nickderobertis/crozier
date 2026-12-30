

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleCloudMlV1ParameterSpecScaleType(enum.StrEnum):
    """
    Optional. How the parameter should be scaled to the hypercube. Leave unset for categorical parameters. Some kind of scaling is strongly recommended for real or integral parameters (e.g., `UNIT_LINEAR_SCALE`).
    """

    NONE = "NONE"
    UNIT_LINEAR_SCALE = "UNIT_LINEAR_SCALE"
    UNIT_LOG_SCALE = "UNIT_LOG_SCALE"
    UNIT_REVERSE_LOG_SCALE = "UNIT_REVERSE_LOG_SCALE"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        unit_linear_scale: typing.Callable[[], T_Result],
        unit_log_scale: typing.Callable[[], T_Result],
        unit_reverse_log_scale: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleCloudMlV1ParameterSpecScaleType.NONE:
            return none()
        if self is GoogleCloudMlV1ParameterSpecScaleType.UNIT_LINEAR_SCALE:
            return unit_linear_scale()
        if self is GoogleCloudMlV1ParameterSpecScaleType.UNIT_LOG_SCALE:
            return unit_log_scale()
        if self is GoogleCloudMlV1ParameterSpecScaleType.UNIT_REVERSE_LOG_SCALE:
            return unit_reverse_log_scale()
