



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .actions_cache_entry import ActionsCacheEntry
    from .actions_cache_usage import ActionsCacheUsage
    from .actions_default_workflow_permissions import ActionsDefaultWorkflowPermissions
    from .actions_default_workflow_permissions_default_workflow_permissions import (
        ActionsDefaultWorkflowPermissionsDefaultWorkflowPermissions,
    )
    from .actions_organization_permissions import ActionsOrganizationPermissions
    from .actions_organization_permissions_allowed_actions import ActionsOrganizationPermissionsAllowedActions
    from .actions_organization_permissions_enabled_repositories import ActionsOrganizationPermissionsEnabledRepositories
    from .actions_public_key import ActionsPublicKey
    from .actions_repository_permissions import ActionsRepositoryPermissions
    from .actions_repository_permissions_allowed_actions import ActionsRepositoryPermissionsAllowedActions
    from .actions_secret import ActionsSecret
    from .actions_variable import ActionsVariable
    from .artifact import Artifact
    from .artifact_workflow_run import ArtifactWorkflowRun
    from .authentication_token import AuthenticationToken
    from .deployment import Deployment
    from .environment_approval import EnvironmentApproval
    from .environment_approval_environments_item import EnvironmentApprovalEnvironmentsItem
    from .environment_approval_state import EnvironmentApprovalState
    from .job import Job
    from .job_conclusion import JobConclusion
    from .job_status import JobStatus
    from .job_step import JobStep
    from .job_step_conclusion import JobStepConclusion
    from .job_step_status import JobStepStatus
    from .minimal_repository import MinimalRepository
    from .oidc_custom_sub import OidcCustomSub
    from .oidc_custom_sub_org import OidcCustomSubOrg
    from .org_actions_secret import OrgActionsSecret
    from .org_actions_secret_visibility import OrgActionsSecretVisibility
    from .pending_deployment import PendingDeployment
    from .pending_deployment_environment import PendingDeploymentEnvironment
    from .pending_deployment_reviewers_item import PendingDeploymentReviewersItem
    from .pending_deployment_reviewers_item_type import PendingDeploymentReviewersItemType
    from .runner_application import RunnerApplication
    from .runner_group import RunnerGroup
    from .runner_label import RunnerLabel
    from .runner_label_type import RunnerLabelType
    from .self_hosted_runner import SelfHostedRunner
    from .simple_commit import SimpleCommit
    from .simple_commit_author import SimpleCommitAuthor
    from .simple_commit_committer import SimpleCommitCommitter
    from .simple_user import SimpleUser
    from .workflow import Workflow
    from .workflow_run import WorkflowRun
    from .workflow_run_conclusion import WorkflowRunConclusion
    from .workflow_run_status import WorkflowRunStatus
    from .workflow_run_usage import WorkflowRunUsage
    from .workflow_run_usage_billable import WorkflowRunUsageBillable
    from .workflow_run_usage_billable_macos import WorkflowRunUsageBillableMacos
    from .workflow_run_usage_billable_ubuntu import WorkflowRunUsageBillableUbuntu
    from .workflow_run_usage_billable_windows import WorkflowRunUsageBillableWindows
    from .workflow_state import WorkflowState
    from .workflow_usage import WorkflowUsage
    from .workflow_usage_billable import WorkflowUsageBillable
    from .workflow_usage_billable_macos import WorkflowUsageBillableMacos
    from .workflow_usage_billable_ubuntu import WorkflowUsageBillableUbuntu
    from .workflow_usage_billable_windows import WorkflowUsageBillableWindows
_dynamic_imports: typing.Dict[str, str] = {
    "ActionsCacheEntry": ".actions_cache_entry",
    "ActionsCacheUsage": ".actions_cache_usage",
    "ActionsDefaultWorkflowPermissions": ".actions_default_workflow_permissions",
    "ActionsDefaultWorkflowPermissionsDefaultWorkflowPermissions": ".actions_default_workflow_permissions_default_workflow_permissions",
    "ActionsOrganizationPermissions": ".actions_organization_permissions",
    "ActionsOrganizationPermissionsAllowedActions": ".actions_organization_permissions_allowed_actions",
    "ActionsOrganizationPermissionsEnabledRepositories": ".actions_organization_permissions_enabled_repositories",
    "ActionsPublicKey": ".actions_public_key",
    "ActionsRepositoryPermissions": ".actions_repository_permissions",
    "ActionsRepositoryPermissionsAllowedActions": ".actions_repository_permissions_allowed_actions",
    "ActionsSecret": ".actions_secret",
    "ActionsVariable": ".actions_variable",
    "Artifact": ".artifact",
    "ArtifactWorkflowRun": ".artifact_workflow_run",
    "AuthenticationToken": ".authentication_token",
    "Deployment": ".deployment",
    "EnvironmentApproval": ".environment_approval",
    "EnvironmentApprovalEnvironmentsItem": ".environment_approval_environments_item",
    "EnvironmentApprovalState": ".environment_approval_state",
    "Job": ".job",
    "JobConclusion": ".job_conclusion",
    "JobStatus": ".job_status",
    "JobStep": ".job_step",
    "JobStepConclusion": ".job_step_conclusion",
    "JobStepStatus": ".job_step_status",
    "MinimalRepository": ".minimal_repository",
    "OidcCustomSub": ".oidc_custom_sub",
    "OidcCustomSubOrg": ".oidc_custom_sub_org",
    "OrgActionsSecret": ".org_actions_secret",
    "OrgActionsSecretVisibility": ".org_actions_secret_visibility",
    "PendingDeployment": ".pending_deployment",
    "PendingDeploymentEnvironment": ".pending_deployment_environment",
    "PendingDeploymentReviewersItem": ".pending_deployment_reviewers_item",
    "PendingDeploymentReviewersItemType": ".pending_deployment_reviewers_item_type",
    "RunnerApplication": ".runner_application",
    "RunnerGroup": ".runner_group",
    "RunnerLabel": ".runner_label",
    "RunnerLabelType": ".runner_label_type",
    "SelfHostedRunner": ".self_hosted_runner",
    "SimpleCommit": ".simple_commit",
    "SimpleCommitAuthor": ".simple_commit_author",
    "SimpleCommitCommitter": ".simple_commit_committer",
    "SimpleUser": ".simple_user",
    "Workflow": ".workflow",
    "WorkflowRun": ".workflow_run",
    "WorkflowRunConclusion": ".workflow_run_conclusion",
    "WorkflowRunStatus": ".workflow_run_status",
    "WorkflowRunUsage": ".workflow_run_usage",
    "WorkflowRunUsageBillable": ".workflow_run_usage_billable",
    "WorkflowRunUsageBillableMacos": ".workflow_run_usage_billable_macos",
    "WorkflowRunUsageBillableUbuntu": ".workflow_run_usage_billable_ubuntu",
    "WorkflowRunUsageBillableWindows": ".workflow_run_usage_billable_windows",
    "WorkflowState": ".workflow_state",
    "WorkflowUsage": ".workflow_usage",
    "WorkflowUsageBillable": ".workflow_usage_billable",
    "WorkflowUsageBillableMacos": ".workflow_usage_billable_macos",
    "WorkflowUsageBillableUbuntu": ".workflow_usage_billable_ubuntu",
    "WorkflowUsageBillableWindows": ".workflow_usage_billable_windows",
}


def __getattr__(attr_name: str) -> typing.Any:
    module_name = _dynamic_imports.get(attr_name)
    if module_name is None:
        raise AttributeError(f"No {attr_name} found in _dynamic_imports for module name -> {__name__}")
    try:
        module = import_module(module_name, __package__)
        if module_name == f".{attr_name}":
            return module
        else:
            return getattr(module, attr_name)
    except ImportError as e:
        raise ImportError(f"Failed to import {attr_name} from {module_name}: {e}") from e
    except AttributeError as e:
        raise AttributeError(f"Failed to get {attr_name} from {module_name}: {e}") from e


def __dir__():
    lazy_attrs = list(_dynamic_imports.keys())
    return sorted(lazy_attrs)


__all__ = [
    "ActionsCacheEntry",
    "ActionsCacheUsage",
    "ActionsDefaultWorkflowPermissions",
    "ActionsDefaultWorkflowPermissionsDefaultWorkflowPermissions",
    "ActionsOrganizationPermissions",
    "ActionsOrganizationPermissionsAllowedActions",
    "ActionsOrganizationPermissionsEnabledRepositories",
    "ActionsPublicKey",
    "ActionsRepositoryPermissions",
    "ActionsRepositoryPermissionsAllowedActions",
    "ActionsSecret",
    "ActionsVariable",
    "Artifact",
    "ArtifactWorkflowRun",
    "AuthenticationToken",
    "Deployment",
    "EnvironmentApproval",
    "EnvironmentApprovalEnvironmentsItem",
    "EnvironmentApprovalState",
    "Job",
    "JobConclusion",
    "JobStatus",
    "JobStep",
    "JobStepConclusion",
    "JobStepStatus",
    "MinimalRepository",
    "OidcCustomSub",
    "OidcCustomSubOrg",
    "OrgActionsSecret",
    "OrgActionsSecretVisibility",
    "PendingDeployment",
    "PendingDeploymentEnvironment",
    "PendingDeploymentReviewersItem",
    "PendingDeploymentReviewersItemType",
    "RunnerApplication",
    "RunnerGroup",
    "RunnerLabel",
    "RunnerLabelType",
    "SelfHostedRunner",
    "SimpleCommit",
    "SimpleCommitAuthor",
    "SimpleCommitCommitter",
    "SimpleUser",
    "Workflow",
    "WorkflowRun",
    "WorkflowRunConclusion",
    "WorkflowRunStatus",
    "WorkflowRunUsage",
    "WorkflowRunUsageBillable",
    "WorkflowRunUsageBillableMacos",
    "WorkflowRunUsageBillableUbuntu",
    "WorkflowRunUsageBillableWindows",
    "WorkflowState",
    "WorkflowUsage",
    "WorkflowUsageBillable",
    "WorkflowUsageBillableMacos",
    "WorkflowUsageBillableUbuntu",
    "WorkflowUsageBillableWindows",
]
