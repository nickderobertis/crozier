

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ClusterState(enum.StrEnum):
    """
    Enum related to cluster state.
    """

    CREATED = "created"
    STARTING = "starting"
    STARTED = "started"
    STOPPING = "stopping"
    STOPPED = "stopped"
    DELETING = "deleting"

    def visit(
        self,
        created: typing.Callable[[], T_Result],
        starting: typing.Callable[[], T_Result],
        started: typing.Callable[[], T_Result],
        stopping: typing.Callable[[], T_Result],
        stopped: typing.Callable[[], T_Result],
        deleting: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ClusterState.CREATED:
            return created()
        if self is ClusterState.STARTING:
            return starting()
        if self is ClusterState.STARTED:
            return started()
        if self is ClusterState.STOPPING:
            return stopping()
        if self is ClusterState.STOPPED:
            return stopped()
        if self is ClusterState.DELETING:
            return deleting()
