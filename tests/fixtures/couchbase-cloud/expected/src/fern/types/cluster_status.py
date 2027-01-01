

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ClusterStatus(enum.StrEnum):
    """
    * `draft` - indicates that all fields under database model are mutable.
    * `needs_deploy` - indicates that the new configuration changes have not been applied to the cluster
    * `job_scheduled` - indicates that the new configuration changes have been scheduled to be applied.
    * `deploying` - indicates that database is currently being deployed/new configurations being applied.
    * `deploy_failed` - indicates that the last deployment failed.
    * `deploy_succeeded` - indicates that the last deployment succeeded.
    * `ready` - indicates that the database is ready.
    * `destroying` - indicates that the database is being destroyed.
    * `destroy_failed` - indicates that the database destroy job failed.
    * `destroy_succeeded` - indicates that the database destroy job succeeded.
    * `metrics_failed` - indicates that the database is not serving metrics.
    * `preflight_started` - indicates a preflight check has started on the database
    * `preflight_failed` - indicates a preflight check has failed on the database
    * `preflight_succeeded` - indicates a preflight check has succeeded on the database
    * `management_blocked` - indicates the IAM credentiald for the cloud hosting the databse have been deleted.
    * `upgrading` - indicates the database is being upgrading.
    """

    DRAFT = "draft"
    NEEDS_DEPLOY = "needs_deploy"
    JOB_SCHEDULED = "job_scheduled"
    DEPLOYING = "deploying"
    DEPLOY_FAILED = "deploy_failed"
    DEPLOY_SUCCEEDED = "deploy_succeeded"
    READY = "ready"
    DESTROYING = "destroying"
    DESTROY_FAILED = "destroy_failed"
    DESTROY_SUCCEEDED = "destroy_succeeded"
    METRICS_FAILED = "metrics_failed"
    PREFLIGHT_STARTED = "preflight_started"
    PREFLIGHT_FAILED = "preflight_failed"
    PREFLIGHT_SUCCEEDED = "preflight_succeeded"
    MANAGEMENT_BLOCKED = "management_blocked"
    UPGRADING = "upgrading"

    def visit(
        self,
        draft: typing.Callable[[], T_Result],
        needs_deploy: typing.Callable[[], T_Result],
        job_scheduled: typing.Callable[[], T_Result],
        deploying: typing.Callable[[], T_Result],
        deploy_failed: typing.Callable[[], T_Result],
        deploy_succeeded: typing.Callable[[], T_Result],
        ready: typing.Callable[[], T_Result],
        destroying: typing.Callable[[], T_Result],
        destroy_failed: typing.Callable[[], T_Result],
        destroy_succeeded: typing.Callable[[], T_Result],
        metrics_failed: typing.Callable[[], T_Result],
        preflight_started: typing.Callable[[], T_Result],
        preflight_failed: typing.Callable[[], T_Result],
        preflight_succeeded: typing.Callable[[], T_Result],
        management_blocked: typing.Callable[[], T_Result],
        upgrading: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ClusterStatus.DRAFT:
            return draft()
        if self is ClusterStatus.NEEDS_DEPLOY:
            return needs_deploy()
        if self is ClusterStatus.JOB_SCHEDULED:
            return job_scheduled()
        if self is ClusterStatus.DEPLOYING:
            return deploying()
        if self is ClusterStatus.DEPLOY_FAILED:
            return deploy_failed()
        if self is ClusterStatus.DEPLOY_SUCCEEDED:
            return deploy_succeeded()
        if self is ClusterStatus.READY:
            return ready()
        if self is ClusterStatus.DESTROYING:
            return destroying()
        if self is ClusterStatus.DESTROY_FAILED:
            return destroy_failed()
        if self is ClusterStatus.DESTROY_SUCCEEDED:
            return destroy_succeeded()
        if self is ClusterStatus.METRICS_FAILED:
            return metrics_failed()
        if self is ClusterStatus.PREFLIGHT_STARTED:
            return preflight_started()
        if self is ClusterStatus.PREFLIGHT_FAILED:
            return preflight_failed()
        if self is ClusterStatus.PREFLIGHT_SUCCEEDED:
            return preflight_succeeded()
        if self is ClusterStatus.MANAGEMENT_BLOCKED:
            return management_blocked()
        if self is ClusterStatus.UPGRADING:
            return upgrading()
