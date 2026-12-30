

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DeploymentResponseStatus(enum.StrEnum):
    PENDING_DEPLOY = "pending_deploy"
    DEPLOYING = "deploying"
    AVAILABLE = "available"
    REJECTED = "rejected"
    FAILED = "failed"

    def visit(
        self,
        pending_deploy: typing.Callable[[], T_Result],
        deploying: typing.Callable[[], T_Result],
        available: typing.Callable[[], T_Result],
        rejected: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DeploymentResponseStatus.PENDING_DEPLOY:
            return pending_deploy()
        if self is DeploymentResponseStatus.DEPLOYING:
            return deploying()
        if self is DeploymentResponseStatus.AVAILABLE:
            return available()
        if self is DeploymentResponseStatus.REJECTED:
            return rejected()
        if self is DeploymentResponseStatus.FAILED:
            return failed()
