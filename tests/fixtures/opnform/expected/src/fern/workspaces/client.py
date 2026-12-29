

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.workspace import Workspace
from .raw_client import AsyncRawWorkspacesClient, RawWorkspacesClient
from .types.post_open_workspaces_create_response import PostOpenWorkspacesCreateResponse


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

    def list_workspaces(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[Workspace]:
        """
        Requires `workspaces-read`.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Workspace]
            Successful

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workspaces.list_workspaces()
        """
        _response = self._raw_client.list_workspaces(request_options=request_options)
        return _response.data

    def create_workspace(
        self, *, name: str, emoji: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> PostOpenWorkspacesCreateResponse:
        """
        Requires `workspaces-write`.

        Parameters
        ----------
        name : str

        emoji : typing.Optional[str]
            Emoji or icon representing the workspace.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostOpenWorkspacesCreateResponse
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workspaces.create_workspace(
            name="name",
        )
        """
        _response = self._raw_client.create_workspace(name=name, emoji=emoji, request_options=request_options)
        return _response.data

    def update_workspace(
        self,
        workspace_id: float,
        *,
        id: typing.Optional[float] = OMIT,
        name: typing.Optional[str] = OMIT,
        icon: typing.Optional[str] = OMIT,
        settings: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Workspace:
        """
        Update workspace name or icon. Requires `workspaces-write`.

        Parameters
        ----------
        workspace_id : float

        id : typing.Optional[float]
            The unique identifier for the workspace.

        name : typing.Optional[str]
            The name of the workspace.

        icon : typing.Optional[str]
            The emoji or icon representing the workspace.

        settings : typing.Optional[typing.Dict[str, typing.Any]]
            General settings for the workspace.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Workspace
            Updated

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workspaces.update_workspace(
            workspace_id=1.1,
        )
        """
        _response = self._raw_client.update_workspace(
            workspace_id, id=id, name=name, icon=icon, settings=settings, request_options=request_options
        )
        return _response.data

    def delete_workspace(self, workspace_id: float, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Permanently delete a workspace. Requires `workspaces-write`.

        Parameters
        ----------
        workspace_id : float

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
        client.workspaces.delete_workspace(
            workspace_id=1.1,
        )
        """
        _response = self._raw_client.delete_workspace(workspace_id, request_options=request_options)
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

    async def list_workspaces(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Workspace]:
        """
        Requires `workspaces-read`.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Workspace]
            Successful

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workspaces.list_workspaces()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_workspaces(request_options=request_options)
        return _response.data

    async def create_workspace(
        self, *, name: str, emoji: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> PostOpenWorkspacesCreateResponse:
        """
        Requires `workspaces-write`.

        Parameters
        ----------
        name : str

        emoji : typing.Optional[str]
            Emoji or icon representing the workspace.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostOpenWorkspacesCreateResponse
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workspaces.create_workspace(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_workspace(name=name, emoji=emoji, request_options=request_options)
        return _response.data

    async def update_workspace(
        self,
        workspace_id: float,
        *,
        id: typing.Optional[float] = OMIT,
        name: typing.Optional[str] = OMIT,
        icon: typing.Optional[str] = OMIT,
        settings: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Workspace:
        """
        Update workspace name or icon. Requires `workspaces-write`.

        Parameters
        ----------
        workspace_id : float

        id : typing.Optional[float]
            The unique identifier for the workspace.

        name : typing.Optional[str]
            The name of the workspace.

        icon : typing.Optional[str]
            The emoji or icon representing the workspace.

        settings : typing.Optional[typing.Dict[str, typing.Any]]
            General settings for the workspace.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Workspace
            Updated

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workspaces.update_workspace(
                workspace_id=1.1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_workspace(
            workspace_id, id=id, name=name, icon=icon, settings=settings, request_options=request_options
        )
        return _response.data

    async def delete_workspace(
        self, workspace_id: float, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Permanently delete a workspace. Requires `workspaces-write`.

        Parameters
        ----------
        workspace_id : float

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
            await client.workspaces.delete_workspace(
                workspace_id=1.1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_workspace(workspace_id, request_options=request_options)
        return _response.data
