

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .branch_protection_allow_deletions import BranchProtectionAllowDeletions
from .branch_protection_allow_force_pushes import BranchProtectionAllowForcePushes
from .branch_protection_allow_fork_syncing import BranchProtectionAllowForkSyncing
from .branch_protection_block_creations import BranchProtectionBlockCreations
from .branch_protection_lock_branch import BranchProtectionLockBranch
from .branch_protection_required_conversation_resolution import BranchProtectionRequiredConversationResolution
from .branch_protection_required_linear_history import BranchProtectionRequiredLinearHistory
from .branch_protection_required_signatures import BranchProtectionRequiredSignatures
from .branch_restriction_policy import BranchRestrictionPolicy
from .protected_branch_admin_enforced import ProtectedBranchAdminEnforced
from .protected_branch_pull_request_review import ProtectedBranchPullRequestReview
from .protected_branch_required_status_check import ProtectedBranchRequiredStatusCheck


class BranchProtection(UniversalBaseModel):
    """
    Branch Protection
    """

    url: typing.Optional[str] = None
    enabled: typing.Optional[bool] = None
    required_status_checks: typing.Optional[ProtectedBranchRequiredStatusCheck] = None
    enforce_admins: typing.Optional[ProtectedBranchAdminEnforced] = None
    required_pull_request_reviews: typing.Optional[ProtectedBranchPullRequestReview] = None
    restrictions: typing.Optional[BranchRestrictionPolicy] = None
    required_linear_history: typing.Optional[BranchProtectionRequiredLinearHistory] = None
    allow_force_pushes: typing.Optional[BranchProtectionAllowForcePushes] = None
    allow_deletions: typing.Optional[BranchProtectionAllowDeletions] = None
    block_creations: typing.Optional[BranchProtectionBlockCreations] = None
    required_conversation_resolution: typing.Optional[BranchProtectionRequiredConversationResolution] = None
    name: typing.Optional[str] = None
    protection_url: typing.Optional[str] = None
    required_signatures: typing.Optional[BranchProtectionRequiredSignatures] = None
    lock_branch: typing.Optional[BranchProtectionLockBranch] = pydantic.Field(default=None)
    """
    Whether to set the branch as read-only. If this is true, users will not be able to push to the branch.
    """

    allow_fork_syncing: typing.Optional[BranchProtectionAllowForkSyncing] = pydantic.Field(default=None)
    """
    Whether users can pull changes from upstream when the branch is locked. Set to `true` to allow fork syncing. Set to `false` to prevent fork syncing.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
