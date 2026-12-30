

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AnalysisMethod(enum.StrEnum):
    """
    Enumeration for anomaly detection methods.
    """

    AUTOENCODER = "autoencoder"

    def visit(self, autoencoder: typing.Callable[[], T_Result]) -> T_Result:
        if self is AnalysisMethod.AUTOENCODER:
            return autoencoder()
