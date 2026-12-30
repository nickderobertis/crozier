

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleCloudMlV1CapabilityAvailableAcceleratorsItem(enum.StrEnum):
    ACCELERATOR_TYPE_UNSPECIFIED = "ACCELERATOR_TYPE_UNSPECIFIED"
    NVIDIA_TESLA_K80 = "NVIDIA_TESLA_K80"
    NVIDIA_TESLA_P100 = "NVIDIA_TESLA_P100"
    NVIDIA_TESLA_V100 = "NVIDIA_TESLA_V100"
    NVIDIA_TESLA_P4 = "NVIDIA_TESLA_P4"
    NVIDIA_TESLA_T4 = "NVIDIA_TESLA_T4"
    NVIDIA_TESLA_A100 = "NVIDIA_TESLA_A100"
    TPU_V2 = "TPU_V2"
    TPU_V3 = "TPU_V3"
    TPU_V2POD = "TPU_V2_POD"
    TPU_V3POD = "TPU_V3_POD"
    TPU_V4POD = "TPU_V4_POD"

    def visit(
        self,
        accelerator_type_unspecified: typing.Callable[[], T_Result],
        nvidia_tesla_k80: typing.Callable[[], T_Result],
        nvidia_tesla_p100: typing.Callable[[], T_Result],
        nvidia_tesla_v100: typing.Callable[[], T_Result],
        nvidia_tesla_p4: typing.Callable[[], T_Result],
        nvidia_tesla_t4: typing.Callable[[], T_Result],
        nvidia_tesla_a100: typing.Callable[[], T_Result],
        tpu_v2: typing.Callable[[], T_Result],
        tpu_v3: typing.Callable[[], T_Result],
        tpu_v2pod: typing.Callable[[], T_Result],
        tpu_v3pod: typing.Callable[[], T_Result],
        tpu_v4pod: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleCloudMlV1CapabilityAvailableAcceleratorsItem.ACCELERATOR_TYPE_UNSPECIFIED:
            return accelerator_type_unspecified()
        if self is GoogleCloudMlV1CapabilityAvailableAcceleratorsItem.NVIDIA_TESLA_K80:
            return nvidia_tesla_k80()
        if self is GoogleCloudMlV1CapabilityAvailableAcceleratorsItem.NVIDIA_TESLA_P100:
            return nvidia_tesla_p100()
        if self is GoogleCloudMlV1CapabilityAvailableAcceleratorsItem.NVIDIA_TESLA_V100:
            return nvidia_tesla_v100()
        if self is GoogleCloudMlV1CapabilityAvailableAcceleratorsItem.NVIDIA_TESLA_P4:
            return nvidia_tesla_p4()
        if self is GoogleCloudMlV1CapabilityAvailableAcceleratorsItem.NVIDIA_TESLA_T4:
            return nvidia_tesla_t4()
        if self is GoogleCloudMlV1CapabilityAvailableAcceleratorsItem.NVIDIA_TESLA_A100:
            return nvidia_tesla_a100()
        if self is GoogleCloudMlV1CapabilityAvailableAcceleratorsItem.TPU_V2:
            return tpu_v2()
        if self is GoogleCloudMlV1CapabilityAvailableAcceleratorsItem.TPU_V3:
            return tpu_v3()
        if self is GoogleCloudMlV1CapabilityAvailableAcceleratorsItem.TPU_V2POD:
            return tpu_v2pod()
        if self is GoogleCloudMlV1CapabilityAvailableAcceleratorsItem.TPU_V3POD:
            return tpu_v3pod()
        if self is GoogleCloudMlV1CapabilityAvailableAcceleratorsItem.TPU_V4POD:
            return tpu_v4pod()
