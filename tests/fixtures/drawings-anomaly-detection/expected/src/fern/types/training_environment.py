

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TrainingEnvironment(enum.StrEnum):
    """
    Enumeration for training environments.
    """

    LOCAL = "local"
    SAGEMAKER = "sagemaker"

    def visit(self, local: typing.Callable[[], T_Result], sagemaker: typing.Callable[[], T_Result]) -> T_Result:
        if self is TrainingEnvironment.LOCAL:
            return local()
        if self is TrainingEnvironment.SAGEMAKER:
            return sagemaker()
