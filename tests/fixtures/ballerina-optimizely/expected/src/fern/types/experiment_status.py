

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ExperimentStatus(enum.StrEnum):
    """
    Current state of the Experiment.<br> In Full Stack, this is the Experiment's state in the primary (production) environment.
    """

    RUNNING = "running"
    PAUSED = "paused"
    ARCHIVED = "archived"
    CAMPAIGN_PAUSED = "campaign_paused"
    NOT_STARTED = "not_started"

    def visit(
        self,
        running: typing.Callable[[], T_Result],
        paused: typing.Callable[[], T_Result],
        archived: typing.Callable[[], T_Result],
        campaign_paused: typing.Callable[[], T_Result],
        not_started: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ExperimentStatus.RUNNING:
            return running()
        if self is ExperimentStatus.PAUSED:
            return paused()
        if self is ExperimentStatus.ARCHIVED:
            return archived()
        if self is ExperimentStatus.CAMPAIGN_PAUSED:
            return campaign_paused()
        if self is ExperimentStatus.NOT_STARTED:
            return not_started()
