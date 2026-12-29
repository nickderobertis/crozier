

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .update_branch_protection_request_required_pull_request_reviews_bypass_pull_request_allowances import (
    UpdateBranchProtectionRequestRequiredPullRequestReviewsBypassPullRequestAllowances,
)
from .update_branch_protection_request_required_pull_request_reviews_dismissal_restrictions import (
    UpdateBranchProtectionRequestRequiredPullRequestReviewsDismissalRestrictions,
)


class UpdateBranchProtectionRequestRequiredPullRequestReviews(UniversalBaseModel):
    """
    Require at least one approving review on a pull request, before merging. Set to `null` to disable.
    """

    dismissal_restrictions: typing.Optional[
        UpdateBranchProtectionRequestRequiredPullRequestReviewsDismissalRestrictions
    ] = pydantic.Field(default=None)
    """
    Specify which users, teams, and apps can dismiss pull request reviews. Pass an empty `dismissal_restrictions` object to disable. User and team `dismissal_restrictions` are only available for organization-owned repositories. Omit this parameter for personal repositories.
    """

    dismiss_stale_reviews: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Set to `true` if you want to automatically dismiss approving reviews when someone pushes a new commit.
    """

    require_code_owner_reviews: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Blocks merging pull requests until [code owners](https://docs.github.com/enterprise-server@3.9/articles/about-code-owners/) review them.
    """

    required_approving_review_count: typing.Optional[int] = pydantic.Field(default=None)
    """
    Specify the number of reviewers required to approve pull requests. Use a number between 1 and 6 or 0 to not require reviewers.
    """

    require_last_push_approval: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the most recent push must be approved by someone other than the person who pushed it. Default: `false`.
    """

    bypass_pull_request_allowances: typing.Optional[
        UpdateBranchProtectionRequestRequiredPullRequestReviewsBypassPullRequestAllowances
    ] = pydantic.Field(default=None)
    """
    Allow specific users, teams, or apps to bypass pull request requirements.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
