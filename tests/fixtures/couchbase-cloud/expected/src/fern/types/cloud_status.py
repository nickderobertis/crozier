

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CloudStatus(enum.StrEnum):
    NEEDS_BOOTSTRAP = "needs_bootstrap"
    PREFLIGHT_STARTED = "preflight_started"
    PREFLIGHT_FAILED = "preflight_failed"
    PREFLIGHT_SUCCEEDED = "preflight_succeeded"
    BOOTSTRAP_SUCCEEDED = "bootstrap_succeeded"
    DEPLOYING = "deploying"
    DEPLOY_FAILED = "deploy_failed"
    DEPLOY_SUCCEEDED = "deploy_succeeded"
    READY = "ready"
    DESTROYING = "destroying"
    DESTROY_FAILED = "destroy_failed"
    DESTROY_SUCCEEDED = "destroy_succeeded"
    NEEDS_CLEANUP = "needs_cleanup"
    MANAGEMENT_BLOCKED = "management_blocked"
    UPGRADING = "upgrading"

    def visit(
        self,
        needs_bootstrap: typing.Callable[[], T_Result],
        preflight_started: typing.Callable[[], T_Result],
        preflight_failed: typing.Callable[[], T_Result],
        preflight_succeeded: typing.Callable[[], T_Result],
        bootstrap_succeeded: typing.Callable[[], T_Result],
        deploying: typing.Callable[[], T_Result],
        deploy_failed: typing.Callable[[], T_Result],
        deploy_succeeded: typing.Callable[[], T_Result],
        ready: typing.Callable[[], T_Result],
        destroying: typing.Callable[[], T_Result],
        destroy_failed: typing.Callable[[], T_Result],
        destroy_succeeded: typing.Callable[[], T_Result],
        needs_cleanup: typing.Callable[[], T_Result],
        management_blocked: typing.Callable[[], T_Result],
        upgrading: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CloudStatus.NEEDS_BOOTSTRAP:
            return needs_bootstrap()
        if self is CloudStatus.PREFLIGHT_STARTED:
            return preflight_started()
        if self is CloudStatus.PREFLIGHT_FAILED:
            return preflight_failed()
        if self is CloudStatus.PREFLIGHT_SUCCEEDED:
            return preflight_succeeded()
        if self is CloudStatus.BOOTSTRAP_SUCCEEDED:
            return bootstrap_succeeded()
        if self is CloudStatus.DEPLOYING:
            return deploying()
        if self is CloudStatus.DEPLOY_FAILED:
            return deploy_failed()
        if self is CloudStatus.DEPLOY_SUCCEEDED:
            return deploy_succeeded()
        if self is CloudStatus.READY:
            return ready()
        if self is CloudStatus.DESTROYING:
            return destroying()
        if self is CloudStatus.DESTROY_FAILED:
            return destroy_failed()
        if self is CloudStatus.DESTROY_SUCCEEDED:
            return destroy_succeeded()
        if self is CloudStatus.NEEDS_CLEANUP:
            return needs_cleanup()
        if self is CloudStatus.MANAGEMENT_BLOCKED:
            return management_blocked()
        if self is CloudStatus.UPGRADING:
            return upgrading()
