

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.workspace_schema import WorkspaceSchema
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

    def get_workspace(
        self, id_or_slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkspaceSchema:
        """
        Retrieve a workspace for the authenticated user.

        Parameters
        ----------
        id_or_slug : str
            The ID or slug of the workspace.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkspaceSchema
            The retrieved workspace

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workspaces.get_workspace(
            id_or_slug="idOrSlug",
        )
        """
        _response = self._raw_client.get_workspace(id_or_slug, request_options=request_options)
        return _response.data

    def update_workspace(
        self,
        id_or_slug: str,
        *,
        name: typing.Optional[str] = OMIT,
        slug: typing.Optional[str] = OMIT,
        logo: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WorkspaceSchema:
        """
        Update a workspace by ID or slug.

        Parameters
        ----------
        id_or_slug : str
            The ID or slug of the workspace to update.

        name : typing.Optional[str]

        slug : typing.Optional[str]

        logo : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkspaceSchema
            The updated workspace.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workspaces.update_workspace(
            id_or_slug="idOrSlug",
        )
        """
        _response = self._raw_client.update_workspace(
            id_or_slug, name=name, slug=slug, logo=logo, request_options=request_options
        )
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

    async def get_workspace(
        self, id_or_slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkspaceSchema:
        """
        Retrieve a workspace for the authenticated user.

        Parameters
        ----------
        id_or_slug : str
            The ID or slug of the workspace.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkspaceSchema
            The retrieved workspace

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workspaces.get_workspace(
                id_or_slug="idOrSlug",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_workspace(id_or_slug, request_options=request_options)
        return _response.data

    async def update_workspace(
        self,
        id_or_slug: str,
        *,
        name: typing.Optional[str] = OMIT,
        slug: typing.Optional[str] = OMIT,
        logo: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WorkspaceSchema:
        """
        Update a workspace by ID or slug.

        Parameters
        ----------
        id_or_slug : str
            The ID or slug of the workspace to update.

        name : typing.Optional[str]

        slug : typing.Optional[str]

        logo : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkspaceSchema
            The updated workspace.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workspaces.update_workspace(
                id_or_slug="idOrSlug",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_workspace(
            id_or_slug, name=name, slug=slug, logo=logo, request_options=request_options
        )
        return _response.data
