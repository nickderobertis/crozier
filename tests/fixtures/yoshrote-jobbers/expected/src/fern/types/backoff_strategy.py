

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BackoffStrategy(enum.StrEnum):
    """
    Backoff strategy to use when retrying a task.
    """

    CONSTANT = "constant"
    LINEAR = "linear"
    EXPONENTIAL = "exponential"
    EXPONENTIAL_JITTER = "exponential_jitter"

    def visit(
        self,
        constant: typing.Callable[[], T_Result],
        linear: typing.Callable[[], T_Result],
        exponential: typing.Callable[[], T_Result],
        exponential_jitter: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BackoffStrategy.CONSTANT:
            return constant()
        if self is BackoffStrategy.LINEAR:
            return linear()
        if self is BackoffStrategy.EXPONENTIAL:
            return exponential()
        if self is BackoffStrategy.EXPONENTIAL_JITTER:
            return exponential_jitter()
