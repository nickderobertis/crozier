

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.protected_branch_pull_request_review import ProtectedBranchPullRequestReview
from .raw_client import AsyncRawProtectionsClient, RawProtectionsClient
from .types.update_pull_request_review_protection_request_bypass_pull_request_allowances import (
    UpdatePullRequestReviewProtectionRequestBypassPullRequestAllowances,
)
from .types.update_pull_request_review_protection_request_dismissal_restrictions import (
    UpdatePullRequestReviewProtectionRequestDismissalRestrictions,
)


OMIT = typing.cast(typing.Any, ...)


class ProtectionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawProtectionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawProtectionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawProtectionsClient
        """
        return self._raw_client

    def update_pull_request_review_protection(
        self,
        owner: str,
        repo: str,
        branch: str,
        *,
        dismissal_restrictions: typing.Optional[UpdatePullRequestReviewProtectionRequestDismissalRestrictions] = OMIT,
        dismiss_stale_reviews: typing.Optional[bool] = OMIT,
        require_code_owner_reviews: typing.Optional[bool] = OMIT,
        required_approving_review_count: typing.Optional[int] = OMIT,
        require_last_push_approval: typing.Optional[bool] = OMIT,
        bypass_pull_request_allowances: typing.Optional[
            UpdatePullRequestReviewProtectionRequestBypassPullRequestAllowances
        ] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProtectedBranchPullRequestReview:
        """
        Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

        Updating pull request review enforcement requires admin or owner permissions to the repository and branch protection to be enabled.

        **Note**: Passing new arrays of `users` and `teams` replaces their previous values.

        Parameters
        ----------
        owner : str
            The account owner of the repository. The name is not case sensitive.

        repo : str
            The name of the repository without the `.git` extension. The name is not case sensitive.

        branch : str
            The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).

        dismissal_restrictions : typing.Optional[UpdatePullRequestReviewProtectionRequestDismissalRestrictions]
            Specify which users, teams, and apps can dismiss pull request reviews. Pass an empty `dismissal_restrictions` object to disable. User and team `dismissal_restrictions` are only available for organization-owned repositories. Omit this parameter for personal repositories.

        dismiss_stale_reviews : typing.Optional[bool]
            Set to `true` if you want to automatically dismiss approving reviews when someone pushes a new commit.

        require_code_owner_reviews : typing.Optional[bool]
            Blocks merging pull requests until [code owners](https://docs.github.com/enterprise-server@3.9/articles/about-code-owners/) have reviewed.

        required_approving_review_count : typing.Optional[int]
            Specifies the number of reviewers required to approve pull requests. Use a number between 1 and 6 or 0 to not require reviewers.

        require_last_push_approval : typing.Optional[bool]
            Whether the most recent push must be approved by someone other than the person who pushed it. Default: `false`

        bypass_pull_request_allowances : typing.Optional[UpdatePullRequestReviewProtectionRequestBypassPullRequestAllowances]
            Allow specific users, teams, or apps to bypass pull request requirements.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProtectedBranchPullRequestReview
            Response

        Examples
        --------
        from fern.protections import (
            UpdatePullRequestReviewProtectionRequestBypassPullRequestAllowances,
            UpdatePullRequestReviewProtectionRequestDismissalRestrictions,
        )

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.protections.update_pull_request_review_protection(
            owner="owner",
            repo="repo",
            branch="branch",
            dismissal_restrictions=UpdatePullRequestReviewProtectionRequestDismissalRestrictions(
                users=["octocat"],
                teams=["justice-league"],
                apps=["octoapp"],
            ),
            dismiss_stale_reviews=True,
            require_code_owner_reviews=True,
            required_approving_review_count=2,
            require_last_push_approval=True,
            bypass_pull_request_allowances=UpdatePullRequestReviewProtectionRequestBypassPullRequestAllowances(
                users=["octocat"],
                teams=["justice-league"],
                apps=["octoapp"],
            ),
        )
        """
        _response = self._raw_client.update_pull_request_review_protection(
            owner,
            repo,
            branch,
            dismissal_restrictions=dismissal_restrictions,
            dismiss_stale_reviews=dismiss_stale_reviews,
            require_code_owner_reviews=require_code_owner_reviews,
            required_approving_review_count=required_approving_review_count,
            require_last_push_approval=require_last_push_approval,
            bypass_pull_request_allowances=bypass_pull_request_allowances,
            request_options=request_options,
        )
        return _response.data


class AsyncProtectionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawProtectionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawProtectionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawProtectionsClient
        """
        return self._raw_client

    async def update_pull_request_review_protection(
        self,
        owner: str,
        repo: str,
        branch: str,
        *,
        dismissal_restrictions: typing.Optional[UpdatePullRequestReviewProtectionRequestDismissalRestrictions] = OMIT,
        dismiss_stale_reviews: typing.Optional[bool] = OMIT,
        require_code_owner_reviews: typing.Optional[bool] = OMIT,
        required_approving_review_count: typing.Optional[int] = OMIT,
        require_last_push_approval: typing.Optional[bool] = OMIT,
        bypass_pull_request_allowances: typing.Optional[
            UpdatePullRequestReviewProtectionRequestBypassPullRequestAllowances
        ] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProtectedBranchPullRequestReview:
        """
        Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

        Updating pull request review enforcement requires admin or owner permissions to the repository and branch protection to be enabled.

        **Note**: Passing new arrays of `users` and `teams` replaces their previous values.

        Parameters
        ----------
        owner : str
            The account owner of the repository. The name is not case sensitive.

        repo : str
            The name of the repository without the `.git` extension. The name is not case sensitive.

        branch : str
            The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).

        dismissal_restrictions : typing.Optional[UpdatePullRequestReviewProtectionRequestDismissalRestrictions]
            Specify which users, teams, and apps can dismiss pull request reviews. Pass an empty `dismissal_restrictions` object to disable. User and team `dismissal_restrictions` are only available for organization-owned repositories. Omit this parameter for personal repositories.

        dismiss_stale_reviews : typing.Optional[bool]
            Set to `true` if you want to automatically dismiss approving reviews when someone pushes a new commit.

        require_code_owner_reviews : typing.Optional[bool]
            Blocks merging pull requests until [code owners](https://docs.github.com/enterprise-server@3.9/articles/about-code-owners/) have reviewed.

        required_approving_review_count : typing.Optional[int]
            Specifies the number of reviewers required to approve pull requests. Use a number between 1 and 6 or 0 to not require reviewers.

        require_last_push_approval : typing.Optional[bool]
            Whether the most recent push must be approved by someone other than the person who pushed it. Default: `false`

        bypass_pull_request_allowances : typing.Optional[UpdatePullRequestReviewProtectionRequestBypassPullRequestAllowances]
            Allow specific users, teams, or apps to bypass pull request requirements.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProtectedBranchPullRequestReview
            Response

        Examples
        --------
        import asyncio

        from fern.protections import (
            UpdatePullRequestReviewProtectionRequestBypassPullRequestAllowances,
            UpdatePullRequestReviewProtectionRequestDismissalRestrictions,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.protections.update_pull_request_review_protection(
                owner="owner",
                repo="repo",
                branch="branch",
                dismissal_restrictions=UpdatePullRequestReviewProtectionRequestDismissalRestrictions(
                    users=["octocat"],
                    teams=["justice-league"],
                    apps=["octoapp"],
                ),
                dismiss_stale_reviews=True,
                require_code_owner_reviews=True,
                required_approving_review_count=2,
                require_last_push_approval=True,
                bypass_pull_request_allowances=UpdatePullRequestReviewProtectionRequestBypassPullRequestAllowances(
                    users=["octocat"],
                    teams=["justice-league"],
                    apps=["octoapp"],
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_pull_request_review_protection(
            owner,
            repo,
            branch,
            dismissal_restrictions=dismissal_restrictions,
            dismiss_stale_reviews=dismiss_stale_reviews,
            require_code_owner_reviews=require_code_owner_reviews,
            required_approving_review_count=required_approving_review_count,
            require_last_push_approval=require_last_push_approval,
            bypass_pull_request_allowances=bypass_pull_request_allowances,
            request_options=request_options,
        )
        return _response.data
