

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleCloudMlV1MetricSpecName(enum.StrEnum):
    """
    metric name.
    """

    METRIC_NAME_UNSPECIFIED = "METRIC_NAME_UNSPECIFIED"
    CPU_USAGE = "CPU_USAGE"
    GPU_DUTY_CYCLE = "GPU_DUTY_CYCLE"

    def visit(
        self,
        metric_name_unspecified: typing.Callable[[], T_Result],
        cpu_usage: typing.Callable[[], T_Result],
        gpu_duty_cycle: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleCloudMlV1MetricSpecName.METRIC_NAME_UNSPECIFIED:
            return metric_name_unspecified()
        if self is GoogleCloudMlV1MetricSpecName.CPU_USAGE:
            return cpu_usage()
        if self is GoogleCloudMlV1MetricSpecName.GPU_DUTY_CYCLE:
            return gpu_duty_cycle()
