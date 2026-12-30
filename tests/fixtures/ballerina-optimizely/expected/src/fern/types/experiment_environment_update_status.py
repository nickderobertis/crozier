

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ExperimentEnvironmentUpdateStatus(enum.StrEnum):
    """
    Update the Experiment's status in different Environments based on the environment key.
    """

    NOT_STARTED = "not_started"
    RUNNING = "running"
    PAUSED = "paused"

    def visit(
        self,
        not_started: typing.Callable[[], T_Result],
        running: typing.Callable[[], T_Result],
        paused: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ExperimentEnvironmentUpdateStatus.NOT_STARTED:
            return not_started()
        if self is ExperimentEnvironmentUpdateStatus.RUNNING:
            return running()
        if self is ExperimentEnvironmentUpdateStatus.PAUSED:
            return paused()
