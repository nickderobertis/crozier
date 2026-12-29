

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.actions_variable import ActionsVariable
from .raw_client import AsyncRawVariablesClient, RawVariablesClient
from .types.list_repo_variables_response import ListRepoVariablesResponse


OMIT = typing.cast(typing.Any, ...)


class VariablesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawVariablesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawVariablesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawVariablesClient
        """
        return self._raw_client

    def list_repo_variables(
        self,
        owner: str,
        repo: str,
        *,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListRepoVariablesResponse:
        """
        Lists all repository variables.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        per_page : typing.Optional[int]
            The number of results per page (max 100).

        page : typing.Optional[int]
            The page number of the results to fetch.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListRepoVariablesResponse
            Successfully retrieved variables

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.variables.list_repo_variables(
            owner="owner",
            repo="repo",
        )
        """
        _response = self._raw_client.list_repo_variables(
            owner, repo, per_page=per_page, page=page, request_options=request_options
        )
        return _response.data

    def create_repo_variable(
        self, owner: str, repo: str, *, name: str, value: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Creates a repository variable that you can reference in a GitHub Actions workflow.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        name : str

        value : str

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
        client.variables.create_repo_variable(
            owner="owner",
            repo="repo",
            name="Example Title",
            value="example_value",
        )
        """
        _response = self._raw_client.create_repo_variable(
            owner, repo, name=name, value=value, request_options=request_options
        )
        return _response.data

    def get_repo_variable(
        self, owner: str, repo: str, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionsVariable:
        """
        Gets a specific variable in a repository.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        name : str
            The name of the variable.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionsVariable
            Successfully retrieved variable

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.variables.get_repo_variable(
            owner="owner",
            repo="repo",
            name="name",
        )
        """
        _response = self._raw_client.get_repo_variable(owner, repo, name, request_options=request_options)
        return _response.data

    def delete_repo_variable(
        self, owner: str, repo: str, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes a repository variable using the variable name.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        name : str
            The name of the variable.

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
        client.variables.delete_repo_variable(
            owner="owner",
            repo="repo",
            name="name",
        )
        """
        _response = self._raw_client.delete_repo_variable(owner, repo, name, request_options=request_options)
        return _response.data

    def update_repo_variable(
        self,
        owner: str,
        repo: str,
        name_path_param: str,
        *,
        name: typing.Optional[str] = OMIT,
        value: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Updates a repository variable that you can reference in a GitHub Actions workflow.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        name_path_param : str
            The name of the variable.

        name : typing.Optional[str]

        value : typing.Optional[str]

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
        client.variables.update_repo_variable(
            owner="owner",
            repo="repo",
            name_path_param="name",
            name="Example Title",
            value="example_value",
        )
        """
        _response = self._raw_client.update_repo_variable(
            owner, repo, name_path_param, name=name, value=value, request_options=request_options
        )
        return _response.data


class AsyncVariablesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawVariablesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawVariablesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawVariablesClient
        """
        return self._raw_client

    async def list_repo_variables(
        self,
        owner: str,
        repo: str,
        *,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListRepoVariablesResponse:
        """
        Lists all repository variables.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        per_page : typing.Optional[int]
            The number of results per page (max 100).

        page : typing.Optional[int]
            The page number of the results to fetch.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListRepoVariablesResponse
            Successfully retrieved variables

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.variables.list_repo_variables(
                owner="owner",
                repo="repo",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_repo_variables(
            owner, repo, per_page=per_page, page=page, request_options=request_options
        )
        return _response.data

    async def create_repo_variable(
        self, owner: str, repo: str, *, name: str, value: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Creates a repository variable that you can reference in a GitHub Actions workflow.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        name : str

        value : str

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
            await client.variables.create_repo_variable(
                owner="owner",
                repo="repo",
                name="Example Title",
                value="example_value",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_repo_variable(
            owner, repo, name=name, value=value, request_options=request_options
        )
        return _response.data

    async def get_repo_variable(
        self, owner: str, repo: str, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionsVariable:
        """
        Gets a specific variable in a repository.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        name : str
            The name of the variable.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionsVariable
            Successfully retrieved variable

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.variables.get_repo_variable(
                owner="owner",
                repo="repo",
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_repo_variable(owner, repo, name, request_options=request_options)
        return _response.data

    async def delete_repo_variable(
        self, owner: str, repo: str, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes a repository variable using the variable name.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        name : str
            The name of the variable.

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
            await client.variables.delete_repo_variable(
                owner="owner",
                repo="repo",
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_repo_variable(owner, repo, name, request_options=request_options)
        return _response.data

    async def update_repo_variable(
        self,
        owner: str,
        repo: str,
        name_path_param: str,
        *,
        name: typing.Optional[str] = OMIT,
        value: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Updates a repository variable that you can reference in a GitHub Actions workflow.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        name_path_param : str
            The name of the variable.

        name : typing.Optional[str]

        value : typing.Optional[str]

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
            await client.variables.update_repo_variable(
                owner="owner",
                repo="repo",
                name_path_param="name",
                name="Example Title",
                value="example_value",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_repo_variable(
            owner, repo, name_path_param, name=name, value=value, request_options=request_options
        )
        return _response.data
