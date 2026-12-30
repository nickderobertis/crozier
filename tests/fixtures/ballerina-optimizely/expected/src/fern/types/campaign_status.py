

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CampaignStatus(enum.StrEnum):
    """
    Current state of the Campaign. not_started means the Campaign has never been published to the world. running means the Campaign is currently live to the world. paused means the Campaign has been published, but is currently not running. archived means the Campaign is paused and not visible in the web UI.
    """

    NOT_STARTED = "not_started"
    RUNNING = "running"
    PAUSED = "paused"
    ARCHIVED = "archived"

    def visit(
        self,
        not_started: typing.Callable[[], T_Result],
        running: typing.Callable[[], T_Result],
        paused: typing.Callable[[], T_Result],
        archived: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CampaignStatus.NOT_STARTED:
            return not_started()
        if self is CampaignStatus.RUNNING:
            return running()
        if self is CampaignStatus.PAUSED:
            return paused()
        if self is CampaignStatus.ARCHIVED:
            return archived()
