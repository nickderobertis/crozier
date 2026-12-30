

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ModelStatus(enum.StrEnum):
    """
    Enumeration for model training status.
    """

    TRAINING = "training"
    READY = "ready"
    FAILED = "failed"
    INSUFFICIENT_DATA = "insufficient_data"

    def visit(
        self,
        training: typing.Callable[[], T_Result],
        ready: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        insufficient_data: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ModelStatus.TRAINING:
            return training()
        if self is ModelStatus.READY:
            return ready()
        if self is ModelStatus.FAILED:
            return failed()
        if self is ModelStatus.INSUFFICIENT_DATA:
            return insufficient_data()
