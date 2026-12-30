

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WorkerConnectionStatus(enum.StrEnum):
    """
    What the watchdog last observed about the worker process it supervises.

    ``PENDING`` is the pre-observation value the state container is created
    with: a watchdog exists but has not yet completed a probe, which is not the
    same claim as ``DOWN``. ``UP`` and ``DOWN`` are settled observations,
    ``RESTARTING`` is the window in which the watchdog is deliberately replacing
    the process, and ``UNKNOWN`` is what a reader gets when no worker state
    container exists at all - a gateway configured without a supervised worker.
    """

    PENDING = "pending"
    UP = "up"
    DOWN = "down"
    RESTARTING = "restarting"
    UNKNOWN = "unknown"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        up: typing.Callable[[], T_Result],
        down: typing.Callable[[], T_Result],
        restarting: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is WorkerConnectionStatus.PENDING:
            return pending()
        if self is WorkerConnectionStatus.UP:
            return up()
        if self is WorkerConnectionStatus.DOWN:
            return down()
        if self is WorkerConnectionStatus.RESTARTING:
            return restarting()
        if self is WorkerConnectionStatus.UNKNOWN:
            return unknown()
