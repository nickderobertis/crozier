

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NodeState(enum.StrEnum):
    """
    Enum related to node state.
    """

    CREATED = "created"
    PROVISIONING = "provisioning"
    PROVISIONING_FAILED = "provisioning-failed"
    PROVISIONED = "provisioned"
    STARTING = "starting"
    STARTING_FAILED = "starting-failed"
    STARTED = "started"
    STOPPING = "stopping"
    STOPPED = "stopped"
    DELETING = "deleting"

    def visit(
        self,
        created: typing.Callable[[], T_Result],
        provisioning: typing.Callable[[], T_Result],
        provisioning_failed: typing.Callable[[], T_Result],
        provisioned: typing.Callable[[], T_Result],
        starting: typing.Callable[[], T_Result],
        starting_failed: typing.Callable[[], T_Result],
        started: typing.Callable[[], T_Result],
        stopping: typing.Callable[[], T_Result],
        stopped: typing.Callable[[], T_Result],
        deleting: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NodeState.CREATED:
            return created()
        if self is NodeState.PROVISIONING:
            return provisioning()
        if self is NodeState.PROVISIONING_FAILED:
            return provisioning_failed()
        if self is NodeState.PROVISIONED:
            return provisioned()
        if self is NodeState.STARTING:
            return starting()
        if self is NodeState.STARTING_FAILED:
            return starting_failed()
        if self is NodeState.STARTED:
            return started()
        if self is NodeState.STOPPING:
            return stopping()
        if self is NodeState.STOPPED:
            return stopped()
        if self is NodeState.DELETING:
            return deleting()
