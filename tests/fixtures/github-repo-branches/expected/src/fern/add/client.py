

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawAddClient, RawAddClient
from .types.add_status_check_contexts_request_body import AddStatusCheckContextsRequestBody


OMIT = typing.cast(typing.Any, ...)


class AddClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAddClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAddClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAddClient
        """
        return self._raw_client

    def status_check_contexts(
        self,
        owner: str,
        repo: str,
        branch: str,
        *,
        request: AddStatusCheckContextsRequestBody,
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

        request : AddStatusCheckContextsRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            Response

        Examples
        --------
        from fern.add import AddStatusCheckContextsRequestBodyContexts

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.add.status_check_contexts(
            owner="owner",
            repo="repo",
            branch="branch",
            request=AddStatusCheckContextsRequestBodyContexts(
                contexts=[
                    "continuous-integration/travis-ci",
                    "continuous-integration/jenkins",
                ],
            ),
        )
        """
        _response = self._raw_client.status_check_contexts(
            owner, repo, branch, request=request, request_options=request_options
        )
        return _response.data


class AsyncAddClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAddClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAddClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAddClient
        """
        return self._raw_client

    async def status_check_contexts(
        self,
        owner: str,
        repo: str,
        branch: str,
        *,
        request: AddStatusCheckContextsRequestBody,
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

        request : AddStatusCheckContextsRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            Response

        Examples
        --------
        import asyncio

        from fern.add import AddStatusCheckContextsRequestBodyContexts

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.add.status_check_contexts(
                owner="owner",
                repo="repo",
                branch="branch",
                request=AddStatusCheckContextsRequestBodyContexts(
                    contexts=[
                        "continuous-integration/travis-ci",
                        "continuous-integration/jenkins",
                    ],
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.status_check_contexts(
            owner, repo, branch, request=request, request_options=request_options
        )
        return _response.data
