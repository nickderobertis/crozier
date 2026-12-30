

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .branch_restriction_policy import BranchRestrictionPolicy
from .protected_branch_allow_deletions import ProtectedBranchAllowDeletions
from .protected_branch_allow_force_pushes import ProtectedBranchAllowForcePushes
from .protected_branch_allow_fork_syncing import ProtectedBranchAllowForkSyncing
from .protected_branch_block_creations import ProtectedBranchBlockCreations
from .protected_branch_enforce_admins import ProtectedBranchEnforceAdmins
from .protected_branch_lock_branch import ProtectedBranchLockBranch
from .protected_branch_required_conversation_resolution import ProtectedBranchRequiredConversationResolution
from .protected_branch_required_linear_history import ProtectedBranchRequiredLinearHistory
from .protected_branch_required_pull_request_reviews import ProtectedBranchRequiredPullRequestReviews
from .protected_branch_required_signatures import ProtectedBranchRequiredSignatures
from .status_check_policy import StatusCheckPolicy


class ProtectedBranch(UniversalBaseModel):
    """
    Branch protections protect branches
    """

    url: str
    required_status_checks: typing.Optional[StatusCheckPolicy] = None
    required_pull_request_reviews: typing.Optional[ProtectedBranchRequiredPullRequestReviews] = None
    required_signatures: typing.Optional[ProtectedBranchRequiredSignatures] = None
    enforce_admins: typing.Optional[ProtectedBranchEnforceAdmins] = None
    required_linear_history: typing.Optional[ProtectedBranchRequiredLinearHistory] = None
    allow_force_pushes: typing.Optional[ProtectedBranchAllowForcePushes] = None
    allow_deletions: typing.Optional[ProtectedBranchAllowDeletions] = None
    restrictions: typing.Optional[BranchRestrictionPolicy] = None
    required_conversation_resolution: typing.Optional[ProtectedBranchRequiredConversationResolution] = None
    block_creations: typing.Optional[ProtectedBranchBlockCreations] = None
    lock_branch: typing.Optional[ProtectedBranchLockBranch] = pydantic.Field(default=None)
    """
    Whether to set the branch as read-only. If this is true, users will not be able to push to the branch.
    """

    allow_fork_syncing: typing.Optional[ProtectedBranchAllowForkSyncing] = pydantic.Field(default=None)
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
