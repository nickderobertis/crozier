

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.protected_branch_pull_request_review import ProtectedBranchPullRequestReview
from .raw_client import AsyncRawGetClient, RawGetClient


class GetClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawGetClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawGetClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawGetClient
        """
        return self._raw_client

    def pull_request_review_protection(
        self, owner: str, repo: str, branch: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProtectedBranchPullRequestReview:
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
        ProtectedBranchPullRequestReview
            Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.get.pull_request_review_protection(
            owner="owner",
            repo="repo",
            branch="branch",
        )
        """
        _response = self._raw_client.pull_request_review_protection(
            owner, repo, branch, request_options=request_options
        )
        return _response.data


class AsyncGetClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawGetClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawGetClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawGetClient
        """
        return self._raw_client

    async def pull_request_review_protection(
        self, owner: str, repo: str, branch: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProtectedBranchPullRequestReview:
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
        ProtectedBranchPullRequestReview
            Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.get.pull_request_review_protection(
                owner="owner",
                repo="repo",
                branch="branch",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.pull_request_review_protection(
            owner, repo, branch, request_options=request_options
        )
        return _response.data
