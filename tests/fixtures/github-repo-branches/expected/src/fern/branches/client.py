

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.branch_protection import BranchProtection
from ..types.branch_with_protection import BranchWithProtection
from ..types.protected_branch import ProtectedBranch
from .raw_client import AsyncRawBranchesClient, RawBranchesClient
from .types.update_branch_protection_request_required_pull_request_reviews import (
    UpdateBranchProtectionRequestRequiredPullRequestReviews,
)
from .types.update_branch_protection_request_required_status_checks import (
    UpdateBranchProtectionRequestRequiredStatusChecks,
)
from .types.update_branch_protection_request_restrictions import UpdateBranchProtectionRequestRestrictions


OMIT = typing.cast(typing.Any, ...)


class BranchesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawBranchesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawBranchesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawBranchesClient
        """
        return self._raw_client

    def get_branch(
        self, owner: str, repo: str, branch: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BranchWithProtection:
        """
        The Get Branch endpoint retrieves detailed information about a specific branch in a GitHub repository. By making a GET request to /repos/{owner}/{repo}/branches/{branch}, you can access comprehensive data about the branch including its name, commit SHA, protection status, and associated metadata. This operation requires you to provide the repository owner's username, the repository name, and the specific branch name as path parameters. The response includes the branch's latest commit information, protection rules if enabled, and links to related resources. This endpoint is particularly useful for verifying branch existence, checking protection settings, or retrieving the current commit reference before performing operations like merges or deployments.

        Parameters
        ----------
        owner : str
            The account owner of the repository. The name is not case sensitive.

        repo : str
            The name of the repository without the `.git` extension. The name is not case sensitive.

        branch : str
            The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BranchWithProtection
            Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.branches.get_branch(
            owner="owner",
            repo="repo",
            branch="branch",
        )
        """
        _response = self._raw_client.get_branch(owner, repo, branch, request_options=request_options)
        return _response.data

    def get_branch_protection(
        self, owner: str, repo: str, branch: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BranchProtection:
        """
        Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

        Parameters
        ----------
        owner : str
            The account owner of the repository. The name is not case sensitive.

        repo : str
            The name of the repository without the `.git` extension. The name is not case sensitive.

        branch : str
            The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BranchProtection
            Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.branches.get_branch_protection(
            owner="owner",
            repo="repo",
            branch="branch",
        )
        """
        _response = self._raw_client.get_branch_protection(owner, repo, branch, request_options=request_options)
        return _response.data

    def update_branch_protection(
        self,
        owner: str,
        repo: str,
        branch: str,
        *,
        required_status_checks: UpdateBranchProtectionRequestRequiredStatusChecks,
        enforce_admins: bool,
        required_pull_request_reviews: UpdateBranchProtectionRequestRequiredPullRequestReviews,
        restrictions: UpdateBranchProtectionRequestRestrictions,
        required_linear_history: typing.Optional[bool] = OMIT,
        allow_force_pushes: typing.Optional[bool] = OMIT,
        allow_deletions: typing.Optional[bool] = OMIT,
        block_creations: typing.Optional[bool] = OMIT,
        required_conversation_resolution: typing.Optional[bool] = OMIT,
        lock_branch: typing.Optional[bool] = OMIT,
        allow_fork_syncing: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProtectedBranch:
        """
        Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

        Protecting a branch requires admin or owner permissions to the repository.

        **Note**: Passing new arrays of `users` and `teams` replaces their previous values.

        **Note**: The list of users, apps, and teams in total is limited to 100 items.

        Parameters
        ----------
        owner : str
            The account owner of the repository. The name is not case sensitive.

        repo : str
            The name of the repository without the `.git` extension. The name is not case sensitive.

        branch : str
            The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).

        required_status_checks : UpdateBranchProtectionRequestRequiredStatusChecks
            Require status checks to pass before merging. Set to `null` to disable.

        enforce_admins : bool
            Enforce all configured restrictions for administrators. Set to `true` to enforce required status checks for repository administrators. Set to `null` to disable.

        required_pull_request_reviews : UpdateBranchProtectionRequestRequiredPullRequestReviews
            Require at least one approving review on a pull request, before merging. Set to `null` to disable.

        restrictions : UpdateBranchProtectionRequestRestrictions
            Restrict who can push to the protected branch. User, app, and team `restrictions` are only available for organization-owned repositories. Set to `null` to disable.

        required_linear_history : typing.Optional[bool]
            Enforces a linear commit Git history, which prevents anyone from pushing merge commits to a branch. Set to `true` to enforce a linear commit history. Set to `false` to disable a linear commit Git history. Your repository must allow squash merging or rebase merging before you can enable a linear commit history. Default: `false`. For more information, see "[Requiring a linear commit history](https://docs.github.com/enterprise-server@3.9/github/administering-a-repository/requiring-a-linear-commit-history)" in the GitHub Help documentation.

        allow_force_pushes : typing.Optional[bool]
            Permits force pushes to the protected branch by anyone with write access to the repository. Set to `true` to allow force pushes. Set to `false` or `null` to block force pushes. Default: `false`. For more information, see "[Enabling force pushes to a protected branch](https://docs.github.com/enterprise-server@3.9/github/administering-a-repository/enabling-force-pushes-to-a-protected-branch)" in the GitHub Help documentation."

        allow_deletions : typing.Optional[bool]
            Allows deletion of the protected branch by anyone with write access to the repository. Set to `false` to prevent deletion of the protected branch. Default: `false`. For more information, see "[Enabling force pushes to a protected branch](https://docs.github.com/enterprise-server@3.9/github/administering-a-repository/enabling-force-pushes-to-a-protected-branch)" in the GitHub Help documentation.

        block_creations : typing.Optional[bool]
            If set to `true`, the `restrictions` branch protection settings which limits who can push will also block pushes which create new branches, unless the push is initiated by a user, team, or app which has the ability to push. Set to `true` to restrict new branch creation. Default: `false`.

        required_conversation_resolution : typing.Optional[bool]
            Requires all conversations on code to be resolved before a pull request can be merged into a branch that matches this rule. Set to `false` to disable. Default: `false`.

        lock_branch : typing.Optional[bool]
            Whether to set the branch as read-only. If this is true, users will not be able to push to the branch. Default: `false`.

        allow_fork_syncing : typing.Optional[bool]
            Whether users can pull changes from upstream when the branch is locked. Set to `true` to allow fork syncing. Set to `false` to prevent fork syncing. Default: `false`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProtectedBranch
            Response

        Examples
        --------
        from fern.branches import (
            UpdateBranchProtectionRequestRequiredPullRequestReviews,
            UpdateBranchProtectionRequestRequiredPullRequestReviewsBypassPullRequestAllowances,
            UpdateBranchProtectionRequestRequiredPullRequestReviewsDismissalRestrictions,
            UpdateBranchProtectionRequestRequiredStatusChecks,
            UpdateBranchProtectionRequestRestrictions,
        )

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.branches.update_branch_protection(
            owner="owner",
            repo="repo",
            branch="branch",
            required_status_checks=UpdateBranchProtectionRequestRequiredStatusChecks(
                strict=True,
                contexts=["continuous-integration/travis-ci"],
            ),
            enforce_admins=True,
            required_pull_request_reviews=UpdateBranchProtectionRequestRequiredPullRequestReviews(
                dismissal_restrictions=UpdateBranchProtectionRequestRequiredPullRequestReviewsDismissalRestrictions(
                    users=["octocat"],
                    teams=["justice-league"],
                ),
                dismiss_stale_reviews=True,
                require_code_owner_reviews=True,
                required_approving_review_count=2,
                require_last_push_approval=True,
                bypass_pull_request_allowances=UpdateBranchProtectionRequestRequiredPullRequestReviewsBypassPullRequestAllowances(
                    users=["octocat"],
                    teams=["justice-league"],
                ),
            ),
            restrictions=UpdateBranchProtectionRequestRestrictions(
                users=["octocat"],
                teams=["justice-league"],
                apps=["super-ci"],
            ),
            required_linear_history=True,
            allow_force_pushes=True,
            allow_deletions=True,
            block_creations=True,
            required_conversation_resolution=True,
            lock_branch=True,
            allow_fork_syncing=True,
        )
        """
        _response = self._raw_client.update_branch_protection(
            owner,
            repo,
            branch,
            required_status_checks=required_status_checks,
            enforce_admins=enforce_admins,
            required_pull_request_reviews=required_pull_request_reviews,
            restrictions=restrictions,
            required_linear_history=required_linear_history,
            allow_force_pushes=allow_force_pushes,
            allow_deletions=allow_deletions,
            block_creations=block_creations,
            required_conversation_resolution=required_conversation_resolution,
            lock_branch=lock_branch,
            allow_fork_syncing=allow_fork_syncing,
            request_options=request_options,
        )
        return _response.data

    def delete_branch_protection(
        self, owner: str, repo: str, branch: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

        Parameters
        ----------
        owner : str
            The account owner of the repository. The name is not case sensitive.

        repo : str
            The name of the repository without the `.git` extension. The name is not case sensitive.

        branch : str
            The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.branches.delete_branch_protection(
            owner="owner",
            repo="repo",
            branch="branch",
        )
        """
        _response = self._raw_client.delete_branch_protection(owner, repo, branch, request_options=request_options)
        return _response.data

    def rename_branch(
        self,
        owner: str,
        repo: str,
        branch: str,
        *,
        new_name: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BranchWithProtection:
        """
        Renames a branch in a repository.

        **Note:** Although the API responds immediately, the branch rename process might take some extra time to complete in the background. You won't be able to push to the old branch name while the rename process is in progress. For more information, see "[Renaming a branch](https://docs.github.com/enterprise-server@3.9/github/administering-a-repository/renaming-a-branch)".

        The authenticated user must have push access to the branch. If the branch is the default branch, the authenticated user must also have admin or owner permissions.

        In order to rename the default branch, fine-grained access tokens also need the `administration:write` repository permission.

        Parameters
        ----------
        owner : str
            The account owner of the repository. The name is not case sensitive.

        repo : str
            The name of the repository without the `.git` extension. The name is not case sensitive.

        branch : str
            The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).

        new_name : str
            The new name of the branch.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BranchWithProtection
            Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.branches.rename_branch(
            owner="owner",
            repo="repo",
            branch="branch",
            new_name="my_renamed_branch",
        )
        """
        _response = self._raw_client.rename_branch(
            owner, repo, branch, new_name=new_name, request_options=request_options
        )
        return _response.data


class AsyncBranchesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawBranchesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawBranchesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawBranchesClient
        """
        return self._raw_client

    async def get_branch(
        self, owner: str, repo: str, branch: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BranchWithProtection:
        """
        The Get Branch endpoint retrieves detailed information about a specific branch in a GitHub repository. By making a GET request to /repos/{owner}/{repo}/branches/{branch}, you can access comprehensive data about the branch including its name, commit SHA, protection status, and associated metadata. This operation requires you to provide the repository owner's username, the repository name, and the specific branch name as path parameters. The response includes the branch's latest commit information, protection rules if enabled, and links to related resources. This endpoint is particularly useful for verifying branch existence, checking protection settings, or retrieving the current commit reference before performing operations like merges or deployments.

        Parameters
        ----------
        owner : str
            The account owner of the repository. The name is not case sensitive.

        repo : str
            The name of the repository without the `.git` extension. The name is not case sensitive.

        branch : str
            The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BranchWithProtection
            Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.branches.get_branch(
                owner="owner",
                repo="repo",
                branch="branch",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_branch(owner, repo, branch, request_options=request_options)
        return _response.data

    async def get_branch_protection(
        self, owner: str, repo: str, branch: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BranchProtection:
        """
        Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

        Parameters
        ----------
        owner : str
            The account owner of the repository. The name is not case sensitive.

        repo : str
            The name of the repository without the `.git` extension. The name is not case sensitive.

        branch : str
            The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BranchProtection
            Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.branches.get_branch_protection(
                owner="owner",
                repo="repo",
                branch="branch",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_branch_protection(owner, repo, branch, request_options=request_options)
        return _response.data

    async def update_branch_protection(
        self,
        owner: str,
        repo: str,
        branch: str,
        *,
        required_status_checks: UpdateBranchProtectionRequestRequiredStatusChecks,
        enforce_admins: bool,
        required_pull_request_reviews: UpdateBranchProtectionRequestRequiredPullRequestReviews,
        restrictions: UpdateBranchProtectionRequestRestrictions,
        required_linear_history: typing.Optional[bool] = OMIT,
        allow_force_pushes: typing.Optional[bool] = OMIT,
        allow_deletions: typing.Optional[bool] = OMIT,
        block_creations: typing.Optional[bool] = OMIT,
        required_conversation_resolution: typing.Optional[bool] = OMIT,
        lock_branch: typing.Optional[bool] = OMIT,
        allow_fork_syncing: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProtectedBranch:
        """
        Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

        Protecting a branch requires admin or owner permissions to the repository.

        **Note**: Passing new arrays of `users` and `teams` replaces their previous values.

        **Note**: The list of users, apps, and teams in total is limited to 100 items.

        Parameters
        ----------
        owner : str
            The account owner of the repository. The name is not case sensitive.

        repo : str
            The name of the repository without the `.git` extension. The name is not case sensitive.

        branch : str
            The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).

        required_status_checks : UpdateBranchProtectionRequestRequiredStatusChecks
            Require status checks to pass before merging. Set to `null` to disable.

        enforce_admins : bool
            Enforce all configured restrictions for administrators. Set to `true` to enforce required status checks for repository administrators. Set to `null` to disable.

        required_pull_request_reviews : UpdateBranchProtectionRequestRequiredPullRequestReviews
            Require at least one approving review on a pull request, before merging. Set to `null` to disable.

        restrictions : UpdateBranchProtectionRequestRestrictions
            Restrict who can push to the protected branch. User, app, and team `restrictions` are only available for organization-owned repositories. Set to `null` to disable.

        required_linear_history : typing.Optional[bool]
            Enforces a linear commit Git history, which prevents anyone from pushing merge commits to a branch. Set to `true` to enforce a linear commit history. Set to `false` to disable a linear commit Git history. Your repository must allow squash merging or rebase merging before you can enable a linear commit history. Default: `false`. For more information, see "[Requiring a linear commit history](https://docs.github.com/enterprise-server@3.9/github/administering-a-repository/requiring-a-linear-commit-history)" in the GitHub Help documentation.

        allow_force_pushes : typing.Optional[bool]
            Permits force pushes to the protected branch by anyone with write access to the repository. Set to `true` to allow force pushes. Set to `false` or `null` to block force pushes. Default: `false`. For more information, see "[Enabling force pushes to a protected branch](https://docs.github.com/enterprise-server@3.9/github/administering-a-repository/enabling-force-pushes-to-a-protected-branch)" in the GitHub Help documentation."

        allow_deletions : typing.Optional[bool]
            Allows deletion of the protected branch by anyone with write access to the repository. Set to `false` to prevent deletion of the protected branch. Default: `false`. For more information, see "[Enabling force pushes to a protected branch](https://docs.github.com/enterprise-server@3.9/github/administering-a-repository/enabling-force-pushes-to-a-protected-branch)" in the GitHub Help documentation.

        block_creations : typing.Optional[bool]
            If set to `true`, the `restrictions` branch protection settings which limits who can push will also block pushes which create new branches, unless the push is initiated by a user, team, or app which has the ability to push. Set to `true` to restrict new branch creation. Default: `false`.

        required_conversation_resolution : typing.Optional[bool]
            Requires all conversations on code to be resolved before a pull request can be merged into a branch that matches this rule. Set to `false` to disable. Default: `false`.

        lock_branch : typing.Optional[bool]
            Whether to set the branch as read-only. If this is true, users will not be able to push to the branch. Default: `false`.

        allow_fork_syncing : typing.Optional[bool]
            Whether users can pull changes from upstream when the branch is locked. Set to `true` to allow fork syncing. Set to `false` to prevent fork syncing. Default: `false`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProtectedBranch
            Response

        Examples
        --------
        import asyncio

        from fern.branches import (
            UpdateBranchProtectionRequestRequiredPullRequestReviews,
            UpdateBranchProtectionRequestRequiredPullRequestReviewsBypassPullRequestAllowances,
            UpdateBranchProtectionRequestRequiredPullRequestReviewsDismissalRestrictions,
            UpdateBranchProtectionRequestRequiredStatusChecks,
            UpdateBranchProtectionRequestRestrictions,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.branches.update_branch_protection(
                owner="owner",
                repo="repo",
                branch="branch",
                required_status_checks=UpdateBranchProtectionRequestRequiredStatusChecks(
                    strict=True,
                    contexts=["continuous-integration/travis-ci"],
                ),
                enforce_admins=True,
                required_pull_request_reviews=UpdateBranchProtectionRequestRequiredPullRequestReviews(
                    dismissal_restrictions=UpdateBranchProtectionRequestRequiredPullRequestReviewsDismissalRestrictions(
                        users=["octocat"],
                        teams=["justice-league"],
                    ),
                    dismiss_stale_reviews=True,
                    require_code_owner_reviews=True,
                    required_approving_review_count=2,
                    require_last_push_approval=True,
                    bypass_pull_request_allowances=UpdateBranchProtectionRequestRequiredPullRequestReviewsBypassPullRequestAllowances(
                        users=["octocat"],
                        teams=["justice-league"],
                    ),
                ),
                restrictions=UpdateBranchProtectionRequestRestrictions(
                    users=["octocat"],
                    teams=["justice-league"],
                    apps=["super-ci"],
                ),
                required_linear_history=True,
                allow_force_pushes=True,
                allow_deletions=True,
                block_creations=True,
                required_conversation_resolution=True,
                lock_branch=True,
                allow_fork_syncing=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_branch_protection(
            owner,
            repo,
            branch,
            required_status_checks=required_status_checks,
            enforce_admins=enforce_admins,
            required_pull_request_reviews=required_pull_request_reviews,
            restrictions=restrictions,
            required_linear_history=required_linear_history,
            allow_force_pushes=allow_force_pushes,
            allow_deletions=allow_deletions,
            block_creations=block_creations,
            required_conversation_resolution=required_conversation_resolution,
            lock_branch=lock_branch,
            allow_fork_syncing=allow_fork_syncing,
            request_options=request_options,
        )
        return _response.data

    async def delete_branch_protection(
        self, owner: str, repo: str, branch: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

        Parameters
        ----------
        owner : str
            The account owner of the repository. The name is not case sensitive.

        repo : str
            The name of the repository without the `.git` extension. The name is not case sensitive.

        branch : str
            The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.branches.delete_branch_protection(
                owner="owner",
                repo="repo",
                branch="branch",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_branch_protection(
            owner, repo, branch, request_options=request_options
        )
        return _response.data

    async def rename_branch(
        self,
        owner: str,
        repo: str,
        branch: str,
        *,
        new_name: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BranchWithProtection:
        """
        Renames a branch in a repository.

        **Note:** Although the API responds immediately, the branch rename process might take some extra time to complete in the background. You won't be able to push to the old branch name while the rename process is in progress. For more information, see "[Renaming a branch](https://docs.github.com/enterprise-server@3.9/github/administering-a-repository/renaming-a-branch)".

        The authenticated user must have push access to the branch. If the branch is the default branch, the authenticated user must also have admin or owner permissions.

        In order to rename the default branch, fine-grained access tokens also need the `administration:write` repository permission.

        Parameters
        ----------
        owner : str
            The account owner of the repository. The name is not case sensitive.

        repo : str
            The name of the repository without the `.git` extension. The name is not case sensitive.

        branch : str
            The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).

        new_name : str
            The new name of the branch.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BranchWithProtection
            Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.branches.rename_branch(
                owner="owner",
                repo="repo",
                branch="branch",
                new_name="my_renamed_branch",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.rename_branch(
            owner, repo, branch, new_name=new_name, request_options=request_options
        )
        return _response.data
