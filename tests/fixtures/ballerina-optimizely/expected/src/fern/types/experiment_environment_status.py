

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ExperimentEnvironmentStatus(enum.StrEnum):
    """
    The Experiment's status in different Environments based on the environment key.
    """

    RUNNING = "running"
    PAUSED = "paused"
    NOT_STARTED = "not_started"
    ARCHIVED = "archived"

    def visit(
        self,
        running: typing.Callable[[], T_Result],
        paused: typing.Callable[[], T_Result],
        not_started: typing.Callable[[], T_Result],
        archived: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ExperimentEnvironmentStatus.RUNNING:
            return running()
        if self is ExperimentEnvironmentStatus.PAUSED:
            return paused()
        if self is ExperimentEnvironmentStatus.NOT_STARTED:
            return not_started()
        if self is ExperimentEnvironmentStatus.ARCHIVED:
            return archived()
