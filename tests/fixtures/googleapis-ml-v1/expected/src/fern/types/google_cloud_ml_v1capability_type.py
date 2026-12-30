

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleCloudMlV1CapabilityType(enum.StrEnum):
    TYPE_UNSPECIFIED = "TYPE_UNSPECIFIED"
    TRAINING = "TRAINING"
    BATCH_PREDICTION = "BATCH_PREDICTION"
    ONLINE_PREDICTION = "ONLINE_PREDICTION"

    def visit(
        self,
        type_unspecified: typing.Callable[[], T_Result],
        training: typing.Callable[[], T_Result],
        batch_prediction: typing.Callable[[], T_Result],
        online_prediction: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleCloudMlV1CapabilityType.TYPE_UNSPECIFIED:
            return type_unspecified()
        if self is GoogleCloudMlV1CapabilityType.TRAINING:
            return training()
        if self is GoogleCloudMlV1CapabilityType.BATCH_PREDICTION:
            return batch_prediction()
        if self is GoogleCloudMlV1CapabilityType.ONLINE_PREDICTION:
            return online_prediction()
