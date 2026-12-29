

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .protected_branch_pull_request_review_bypass_pull_request_allowances import (
    ProtectedBranchPullRequestReviewBypassPullRequestAllowances,
)
from .protected_branch_pull_request_review_dismissal_restrictions import (
    ProtectedBranchPullRequestReviewDismissalRestrictions,
)


class ProtectedBranchPullRequestReview(UniversalBaseModel):
    """
    Protected Branch Pull Request Review
    """

    url: typing.Optional[str] = None
    dismissal_restrictions: typing.Optional[ProtectedBranchPullRequestReviewDismissalRestrictions] = None
    bypass_pull_request_allowances: typing.Optional[ProtectedBranchPullRequestReviewBypassPullRequestAllowances] = (
        pydantic.Field(default=None)
    )
    """
    Allow specific users, teams, or apps to bypass pull request requirements.
    """

    dismiss_stale_reviews: bool
    require_code_owner_reviews: bool
    required_approving_review_count: typing.Optional[int] = None
    require_last_push_approval: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the most recent push must be approved by someone other than the person who pushed it.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
