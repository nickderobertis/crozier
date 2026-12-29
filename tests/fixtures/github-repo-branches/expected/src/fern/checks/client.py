

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.status_check_policy import StatusCheckPolicy
from .raw_client import AsyncRawChecksClient, RawChecksClient
from .types.remove_status_check_contexts_request_body import RemoveStatusCheckContextsRequestBody
from .types.set_status_check_contexts_request_body import SetStatusCheckContextsRequestBody
from .types.update_status_check_protection_request_checks_item import UpdateStatusCheckProtectionRequestChecksItem


OMIT = typing.cast(typing.Any, ...)


class ChecksClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawChecksClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawChecksClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawChecksClient
        """
        return self._raw_client

    def get_status_checks_protection(
        self, owner: str, repo: str, branch: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StatusCheckPolicy:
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
        StatusCheckPolicy
            Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.checks.get_status_checks_protection(
            owner="owner",
            repo="repo",
            branch="branch",
        )
        """
        _response = self._raw_client.get_status_checks_protection(owner, repo, branch, request_options=request_options)
        return _response.data

    def remove_status_check_protection(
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
        client.checks.remove_status_check_protection(
            owner="owner",
            repo="repo",
            branch="branch",
        )
        """
        _response = self._raw_client.remove_status_check_protection(
            owner, repo, branch, request_options=request_options
        )
        return _response.data

    def update_status_check_protection(
        self,
        owner: str,
        repo: str,
        branch: str,
        *,
        strict: typing.Optional[bool] = OMIT,
        contexts: typing.Optional[typing.Sequence[str]] = OMIT,
        checks: typing.Optional[typing.Sequence[UpdateStatusCheckProtectionRequestChecksItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StatusCheckPolicy:
        """
        Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

        Updating required status checks requires admin or owner permissions to the repository and branch protection to be enabled.

        Parameters
        ----------
        owner : str
            The account owner of the repository. The name is not case sensitive.

        repo : str
            The name of the repository without the `.git` extension. The name is not case sensitive.

        branch : str
            The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).

        strict : typing.Optional[bool]
            Require branches to be up to date before merging.

        contexts : typing.Optional[typing.Sequence[str]]
            **Deprecated**: The list of status checks to require in order to merge into this branch. If any of these checks have recently been set by a particular GitHub App, they will be required to come from that app in future for the branch to merge. Use `checks` instead of `contexts` for more fine-grained control.

        checks : typing.Optional[typing.Sequence[UpdateStatusCheckProtectionRequestChecksItem]]
            The list of status checks to require in order to merge into this branch.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusCheckPolicy
            Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.checks.update_status_check_protection(
            owner="owner",
            repo="repo",
            branch="branch",
            strict=True,
        )
        """
        _response = self._raw_client.update_status_check_protection(
            owner, repo, branch, strict=strict, contexts=contexts, checks=checks, request_options=request_options
        )
        return _response.data

    def set_status_check_contexts(
        self,
        owner: str,
        repo: str,
        branch: str,
        *,
        request: SetStatusCheckContextsRequestBody,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[str]:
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

        request : SetStatusCheckContextsRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            Response

        Examples
        --------
        from fern.checks import SetStatusCheckContextsRequestBodyContexts

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.checks.set_status_check_contexts(
            owner="owner",
            repo="repo",
            branch="branch",
            request=SetStatusCheckContextsRequestBodyContexts(
                contexts=["continuous-integration/travis-ci"],
            ),
        )
        """
        _response = self._raw_client.set_status_check_contexts(
            owner, repo, branch, request=request, request_options=request_options
        )
        return _response.data

    def remove_status_check_contexts(
        self,
        owner: str,
        repo: str,
        branch: str,
        *,
        request: RemoveStatusCheckContextsRequestBody,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[str]:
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

        request : RemoveStatusCheckContextsRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            Response

        Examples
        --------
        from fern.checks import RemoveStatusCheckContextsRequestBodyContexts

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.checks.remove_status_check_contexts(
            owner="owner",
            repo="repo",
            branch="branch",
            request=RemoveStatusCheckContextsRequestBodyContexts(
                contexts=["continuous-integration/jenkins"],
            ),
        )
        """
        _response = self._raw_client.remove_status_check_contexts(
            owner, repo, branch, request=request, request_options=request_options
        )
        return _response.data


class AsyncChecksClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawChecksClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawChecksClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawChecksClient
        """
        return self._raw_client

    async def get_status_checks_protection(
        self, owner: str, repo: str, branch: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StatusCheckPolicy:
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
        StatusCheckPolicy
            Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.checks.get_status_checks_protection(
                owner="owner",
                repo="repo",
                branch="branch",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_status_checks_protection(
            owner, repo, branch, request_options=request_options
        )
        return _response.data

    async def remove_status_check_protection(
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
            await client.checks.remove_status_check_protection(
                owner="owner",
                repo="repo",
                branch="branch",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_status_check_protection(
            owner, repo, branch, request_options=request_options
        )
        return _response.data

    async def update_status_check_protection(
        self,
        owner: str,
        repo: str,
        branch: str,
        *,
        strict: typing.Optional[bool] = OMIT,
        contexts: typing.Optional[typing.Sequence[str]] = OMIT,
        checks: typing.Optional[typing.Sequence[UpdateStatusCheckProtectionRequestChecksItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StatusCheckPolicy:
        """
        Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

        Updating required status checks requires admin or owner permissions to the repository and branch protection to be enabled.

        Parameters
        ----------
        owner : str
            The account owner of the repository. The name is not case sensitive.

        repo : str
            The name of the repository without the `.git` extension. The name is not case sensitive.

        branch : str
            The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).

        strict : typing.Optional[bool]
            Require branches to be up to date before merging.

        contexts : typing.Optional[typing.Sequence[str]]
            **Deprecated**: The list of status checks to require in order to merge into this branch. If any of these checks have recently been set by a particular GitHub App, they will be required to come from that app in future for the branch to merge. Use `checks` instead of `contexts` for more fine-grained control.

        checks : typing.Optional[typing.Sequence[UpdateStatusCheckProtectionRequestChecksItem]]
            The list of status checks to require in order to merge into this branch.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusCheckPolicy
            Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.checks.update_status_check_protection(
                owner="owner",
                repo="repo",
                branch="branch",
                strict=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_status_check_protection(
            owner, repo, branch, strict=strict, contexts=contexts, checks=checks, request_options=request_options
        )
        return _response.data

    async def set_status_check_contexts(
        self,
        owner: str,
        repo: str,
        branch: str,
        *,
        request: SetStatusCheckContextsRequestBody,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[str]:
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

        request : SetStatusCheckContextsRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            Response

        Examples
        --------
        import asyncio

        from fern.checks import SetStatusCheckContextsRequestBodyContexts

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.checks.set_status_check_contexts(
                owner="owner",
                repo="repo",
                branch="branch",
                request=SetStatusCheckContextsRequestBodyContexts(
                    contexts=["continuous-integration/travis-ci"],
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_status_check_contexts(
            owner, repo, branch, request=request, request_options=request_options
        )
        return _response.data

    async def remove_status_check_contexts(
        self,
        owner: str,
        repo: str,
        branch: str,
        *,
        request: RemoveStatusCheckContextsRequestBody,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[str]:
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

        request : RemoveStatusCheckContextsRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            Response

        Examples
        --------
        import asyncio

        from fern.checks import RemoveStatusCheckContextsRequestBodyContexts

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.checks.remove_status_check_contexts(
                owner="owner",
                repo="repo",
                branch="branch",
                request=RemoveStatusCheckContextsRequestBodyContexts(
                    contexts=["continuous-integration/jenkins"],
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_status_check_contexts(
            owner, repo, branch, request=request, request_options=request_options
        )
        return _response.data
