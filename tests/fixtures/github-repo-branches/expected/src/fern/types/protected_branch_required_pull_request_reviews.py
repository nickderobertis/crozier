

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .protected_branch_required_pull_request_reviews_bypass_pull_request_allowances import (
    ProtectedBranchRequiredPullRequestReviewsBypassPullRequestAllowances,
)
from .protected_branch_required_pull_request_reviews_dismissal_restrictions import (
    ProtectedBranchRequiredPullRequestReviewsDismissalRestrictions,
)


class ProtectedBranchRequiredPullRequestReviews(UniversalBaseModel):
    url: str
    dismiss_stale_reviews: typing.Optional[bool] = None
    require_code_owner_reviews: typing.Optional[bool] = None
    required_approving_review_count: typing.Optional[int] = None
    require_last_push_approval: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the most recent push must be approved by someone other than the person who pushed it.
    """

    dismissal_restrictions: typing.Optional[ProtectedBranchRequiredPullRequestReviewsDismissalRestrictions] = None
    bypass_pull_request_allowances: typing.Optional[
        ProtectedBranchRequiredPullRequestReviewsBypassPullRequestAllowances
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
