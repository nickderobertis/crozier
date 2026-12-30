



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .basic_error import BasicError
    from .branch_protection import BranchProtection
    from .branch_protection_allow_deletions import BranchProtectionAllowDeletions
    from .branch_protection_allow_force_pushes import BranchProtectionAllowForcePushes
    from .branch_protection_allow_fork_syncing import BranchProtectionAllowForkSyncing
    from .branch_protection_block_creations import BranchProtectionBlockCreations
    from .branch_protection_lock_branch import BranchProtectionLockBranch
    from .branch_protection_required_conversation_resolution import BranchProtectionRequiredConversationResolution
    from .branch_protection_required_linear_history import BranchProtectionRequiredLinearHistory
    from .branch_protection_required_signatures import BranchProtectionRequiredSignatures
    from .branch_restriction_policy import BranchRestrictionPolicy
    from .branch_restriction_policy_apps_item import BranchRestrictionPolicyAppsItem
    from .branch_restriction_policy_apps_item_owner import BranchRestrictionPolicyAppsItemOwner
    from .branch_restriction_policy_apps_item_permissions import BranchRestrictionPolicyAppsItemPermissions
    from .branch_restriction_policy_teams_item import BranchRestrictionPolicyTeamsItem
    from .branch_restriction_policy_users_item import BranchRestrictionPolicyUsersItem
    from .branch_with_protection import BranchWithProtection
    from .branch_with_protection_links import BranchWithProtectionLinks
    from .commit import Commit
    from .commit_author import CommitAuthor
    from .commit_commit import CommitCommit
    from .commit_commit_tree import CommitCommitTree
    from .commit_committer import CommitCommitter
    from .commit_parents_item import CommitParentsItem
    from .commit_stats import CommitStats
    from .diff_entry import DiffEntry
    from .diff_entry_status import DiffEntryStatus
    from .empty_object import EmptyObject
    from .integration import Integration
    from .integration_permissions import IntegrationPermissions
    from .nullable_git_user import NullableGitUser
    from .nullable_simple_user import NullableSimpleUser
    from .nullable_team_simple import NullableTeamSimple
    from .protected_branch import ProtectedBranch
    from .protected_branch_admin_enforced import ProtectedBranchAdminEnforced
    from .protected_branch_allow_deletions import ProtectedBranchAllowDeletions
    from .protected_branch_allow_force_pushes import ProtectedBranchAllowForcePushes
    from .protected_branch_allow_fork_syncing import ProtectedBranchAllowForkSyncing
    from .protected_branch_block_creations import ProtectedBranchBlockCreations
    from .protected_branch_enforce_admins import ProtectedBranchEnforceAdmins
    from .protected_branch_lock_branch import ProtectedBranchLockBranch
    from .protected_branch_pull_request_review import ProtectedBranchPullRequestReview
    from .protected_branch_pull_request_review_bypass_pull_request_allowances import (
        ProtectedBranchPullRequestReviewBypassPullRequestAllowances,
    )
    from .protected_branch_pull_request_review_dismissal_restrictions import (
        ProtectedBranchPullRequestReviewDismissalRestrictions,
    )
    from .protected_branch_required_conversation_resolution import ProtectedBranchRequiredConversationResolution
    from .protected_branch_required_linear_history import ProtectedBranchRequiredLinearHistory
    from .protected_branch_required_pull_request_reviews import ProtectedBranchRequiredPullRequestReviews
    from .protected_branch_required_pull_request_reviews_bypass_pull_request_allowances import (
        ProtectedBranchRequiredPullRequestReviewsBypassPullRequestAllowances,
    )
    from .protected_branch_required_pull_request_reviews_dismissal_restrictions import (
        ProtectedBranchRequiredPullRequestReviewsDismissalRestrictions,
    )
    from .protected_branch_required_signatures import ProtectedBranchRequiredSignatures
    from .protected_branch_required_status_check import ProtectedBranchRequiredStatusCheck
    from .protected_branch_required_status_check_checks_item import ProtectedBranchRequiredStatusCheckChecksItem
    from .simple_user import SimpleUser
    from .status_check_policy import StatusCheckPolicy
    from .status_check_policy_checks_item import StatusCheckPolicyChecksItem
    from .team import Team
    from .team_permissions import TeamPermissions
    from .validation_error import ValidationError
    from .validation_error_errors_item import ValidationErrorErrorsItem
    from .validation_error_errors_item_value import ValidationErrorErrorsItemValue
    from .validation_error_simple import ValidationErrorSimple
    from .verification import Verification
_dynamic_imports: typing.Dict[str, str] = {
    "BasicError": ".basic_error",
    "BranchProtection": ".branch_protection",
    "BranchProtectionAllowDeletions": ".branch_protection_allow_deletions",
    "BranchProtectionAllowForcePushes": ".branch_protection_allow_force_pushes",
    "BranchProtectionAllowForkSyncing": ".branch_protection_allow_fork_syncing",
    "BranchProtectionBlockCreations": ".branch_protection_block_creations",
    "BranchProtectionLockBranch": ".branch_protection_lock_branch",
    "BranchProtectionRequiredConversationResolution": ".branch_protection_required_conversation_resolution",
    "BranchProtectionRequiredLinearHistory": ".branch_protection_required_linear_history",
    "BranchProtectionRequiredSignatures": ".branch_protection_required_signatures",
    "BranchRestrictionPolicy": ".branch_restriction_policy",
    "BranchRestrictionPolicyAppsItem": ".branch_restriction_policy_apps_item",
    "BranchRestrictionPolicyAppsItemOwner": ".branch_restriction_policy_apps_item_owner",
    "BranchRestrictionPolicyAppsItemPermissions": ".branch_restriction_policy_apps_item_permissions",
    "BranchRestrictionPolicyTeamsItem": ".branch_restriction_policy_teams_item",
    "BranchRestrictionPolicyUsersItem": ".branch_restriction_policy_users_item",
    "BranchWithProtection": ".branch_with_protection",
    "BranchWithProtectionLinks": ".branch_with_protection_links",
    "Commit": ".commit",
    "CommitAuthor": ".commit_author",
    "CommitCommit": ".commit_commit",
    "CommitCommitTree": ".commit_commit_tree",
    "CommitCommitter": ".commit_committer",
    "CommitParentsItem": ".commit_parents_item",
    "CommitStats": ".commit_stats",
    "DiffEntry": ".diff_entry",
    "DiffEntryStatus": ".diff_entry_status",
    "EmptyObject": ".empty_object",
    "Integration": ".integration",
    "IntegrationPermissions": ".integration_permissions",
    "NullableGitUser": ".nullable_git_user",
    "NullableSimpleUser": ".nullable_simple_user",
    "NullableTeamSimple": ".nullable_team_simple",
    "ProtectedBranch": ".protected_branch",
    "ProtectedBranchAdminEnforced": ".protected_branch_admin_enforced",
    "ProtectedBranchAllowDeletions": ".protected_branch_allow_deletions",
    "ProtectedBranchAllowForcePushes": ".protected_branch_allow_force_pushes",
    "ProtectedBranchAllowForkSyncing": ".protected_branch_allow_fork_syncing",
    "ProtectedBranchBlockCreations": ".protected_branch_block_creations",
    "ProtectedBranchEnforceAdmins": ".protected_branch_enforce_admins",
    "ProtectedBranchLockBranch": ".protected_branch_lock_branch",
    "ProtectedBranchPullRequestReview": ".protected_branch_pull_request_review",
    "ProtectedBranchPullRequestReviewBypassPullRequestAllowances": ".protected_branch_pull_request_review_bypass_pull_request_allowances",
    "ProtectedBranchPullRequestReviewDismissalRestrictions": ".protected_branch_pull_request_review_dismissal_restrictions",
    "ProtectedBranchRequiredConversationResolution": ".protected_branch_required_conversation_resolution",
    "ProtectedBranchRequiredLinearHistory": ".protected_branch_required_linear_history",
    "ProtectedBranchRequiredPullRequestReviews": ".protected_branch_required_pull_request_reviews",
    "ProtectedBranchRequiredPullRequestReviewsBypassPullRequestAllowances": ".protected_branch_required_pull_request_reviews_bypass_pull_request_allowances",
    "ProtectedBranchRequiredPullRequestReviewsDismissalRestrictions": ".protected_branch_required_pull_request_reviews_dismissal_restrictions",
    "ProtectedBranchRequiredSignatures": ".protected_branch_required_signatures",
    "ProtectedBranchRequiredStatusCheck": ".protected_branch_required_status_check",
    "ProtectedBranchRequiredStatusCheckChecksItem": ".protected_branch_required_status_check_checks_item",
    "SimpleUser": ".simple_user",
    "StatusCheckPolicy": ".status_check_policy",
    "StatusCheckPolicyChecksItem": ".status_check_policy_checks_item",
    "Team": ".team",
    "TeamPermissions": ".team_permissions",
    "ValidationError": ".validation_error",
    "ValidationErrorErrorsItem": ".validation_error_errors_item",
    "ValidationErrorErrorsItemValue": ".validation_error_errors_item_value",
    "ValidationErrorSimple": ".validation_error_simple",
    "Verification": ".verification",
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
    "BasicError",
    "BranchProtection",
    "BranchProtectionAllowDeletions",
    "BranchProtectionAllowForcePushes",
    "BranchProtectionAllowForkSyncing",
    "BranchProtectionBlockCreations",
    "BranchProtectionLockBranch",
    "BranchProtectionRequiredConversationResolution",
    "BranchProtectionRequiredLinearHistory",
    "BranchProtectionRequiredSignatures",
    "BranchRestrictionPolicy",
    "BranchRestrictionPolicyAppsItem",
    "BranchRestrictionPolicyAppsItemOwner",
    "BranchRestrictionPolicyAppsItemPermissions",
    "BranchRestrictionPolicyTeamsItem",
    "BranchRestrictionPolicyUsersItem",
    "BranchWithProtection",
    "BranchWithProtectionLinks",
    "Commit",
    "CommitAuthor",
    "CommitCommit",
    "CommitCommitTree",
    "CommitCommitter",
    "CommitParentsItem",
    "CommitStats",
    "DiffEntry",
    "DiffEntryStatus",
    "EmptyObject",
    "Integration",
    "IntegrationPermissions",
    "NullableGitUser",
    "NullableSimpleUser",
    "NullableTeamSimple",
    "ProtectedBranch",
    "ProtectedBranchAdminEnforced",
    "ProtectedBranchAllowDeletions",
    "ProtectedBranchAllowForcePushes",
    "ProtectedBranchAllowForkSyncing",
    "ProtectedBranchBlockCreations",
    "ProtectedBranchEnforceAdmins",
    "ProtectedBranchLockBranch",
    "ProtectedBranchPullRequestReview",
    "ProtectedBranchPullRequestReviewBypassPullRequestAllowances",
    "ProtectedBranchPullRequestReviewDismissalRestrictions",
    "ProtectedBranchRequiredConversationResolution",
    "ProtectedBranchRequiredLinearHistory",
    "ProtectedBranchRequiredPullRequestReviews",
    "ProtectedBranchRequiredPullRequestReviewsBypassPullRequestAllowances",
    "ProtectedBranchRequiredPullRequestReviewsDismissalRestrictions",
    "ProtectedBranchRequiredSignatures",
    "ProtectedBranchRequiredStatusCheck",
    "ProtectedBranchRequiredStatusCheckChecksItem",
    "SimpleUser",
    "StatusCheckPolicy",
    "StatusCheckPolicyChecksItem",
    "Team",
    "TeamPermissions",
    "ValidationError",
    "ValidationErrorErrorsItem",
    "ValidationErrorErrorsItemValue",
    "ValidationErrorSimple",
    "Verification",
]
