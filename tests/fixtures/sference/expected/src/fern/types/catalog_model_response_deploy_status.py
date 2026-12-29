

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CatalogModelResponseDeployStatus(enum.StrEnum):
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
        if self is CatalogModelResponseDeployStatus.PENDING_DEPLOY:
            return pending_deploy()
        if self is CatalogModelResponseDeployStatus.DEPLOYING:
            return deploying()
        if self is CatalogModelResponseDeployStatus.AVAILABLE:
            return available()
        if self is CatalogModelResponseDeployStatus.REJECTED:
            return rejected()
        if self is CatalogModelResponseDeployStatus.FAILED:
            return failed()
