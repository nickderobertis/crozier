

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleCloudMlV1TrainingInputScaleTier(enum.StrEnum):
    """
    Required. Specifies the machine types, the number of replicas for workers and parameter servers.
    """

    BASIC = "BASIC"
    STANDARD1 = "STANDARD_1"
    PREMIUM1 = "PREMIUM_1"
    BASIC_GPU = "BASIC_GPU"
    BASIC_TPU = "BASIC_TPU"
    CUSTOM = "CUSTOM"

    def visit(
        self,
        basic: typing.Callable[[], T_Result],
        standard1: typing.Callable[[], T_Result],
        premium1: typing.Callable[[], T_Result],
        basic_gpu: typing.Callable[[], T_Result],
        basic_tpu: typing.Callable[[], T_Result],
        custom: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleCloudMlV1TrainingInputScaleTier.BASIC:
            return basic()
        if self is GoogleCloudMlV1TrainingInputScaleTier.STANDARD1:
            return standard1()
        if self is GoogleCloudMlV1TrainingInputScaleTier.PREMIUM1:
            return premium1()
        if self is GoogleCloudMlV1TrainingInputScaleTier.BASIC_GPU:
            return basic_gpu()
        if self is GoogleCloudMlV1TrainingInputScaleTier.BASIC_TPU:
            return basic_tpu()
        if self is GoogleCloudMlV1TrainingInputScaleTier.CUSTOM:
            return custom()
