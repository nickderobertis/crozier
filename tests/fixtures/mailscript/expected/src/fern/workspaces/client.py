

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.get_all_workspaces_response import GetAllWorkspacesResponse
from .raw_client import AsyncRawWorkspacesClient, RawWorkspacesClient


OMIT = typing.cast(typing.Any, ...)


class WorkspacesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawWorkspacesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawWorkspacesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawWorkspacesClient
        """
        return self._raw_client

    def get_all_workspaces(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetAllWorkspacesResponse:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAllWorkspacesResponse
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workspaces.get_all_workspaces()
        """
        _response = self._raw_client.get_all_workspaces(request_options=request_options)
        return _response.data

    def add_workspace(self, *, workspace: str, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        An attendant address will be created as well

        Parameters
        ----------
        workspace : str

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
        client.workspaces.add_workspace(
            workspace="workspace",
        )
        """
        _response = self._raw_client.add_workspace(workspace=workspace, request_options=request_options)
        return _response.data


class AsyncWorkspacesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawWorkspacesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawWorkspacesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawWorkspacesClient
        """
        return self._raw_client

    async def get_all_workspaces(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetAllWorkspacesResponse:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAllWorkspacesResponse
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workspaces.get_all_workspaces()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_workspaces(request_options=request_options)
        return _response.data

    async def add_workspace(self, *, workspace: str, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        An attendant address will be created as well

        Parameters
        ----------
        workspace : str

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
            await client.workspaces.add_workspace(
                workspace="workspace",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_workspace(workspace=workspace, request_options=request_options)
        return _response.data
