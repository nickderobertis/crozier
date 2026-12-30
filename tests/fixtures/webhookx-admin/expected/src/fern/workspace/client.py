

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.get_workspaces_request_created_at import GetWorkspacesRequestCreatedAt
from ..types.metadata import Metadata
from ..types.workspace import Workspace
from .raw_client import AsyncRawWorkspaceClient, RawWorkspaceClient
from .types.get_workspaces_request_sort import GetWorkspacesRequestSort
from .types.get_workspaces_response_one import GetWorkspacesResponseOne


OMIT = typing.cast(typing.Any, ...)


class WorkspaceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawWorkspaceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawWorkspaceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawWorkspaceClient
        """
        return self._raw_client

    def list_workspaces(
        self,
        *,
        page_no: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        sort: typing.Optional[GetWorkspacesRequestSort] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        name: typing.Optional[str] = None,
        created_at: typing.Optional[GetWorkspacesRequestCreatedAt] = None,
        metadata: typing.Optional[typing.Dict[str, str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetWorkspacesResponseOne:
        """
        Parameters
        ----------
        page_no : typing.Optional[int]

        page_size : typing.Optional[int]

        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 1000, and the default is 20.

        sort : typing.Optional[GetWorkspacesRequestSort]
            Only id.asc and id.desc are supported.

        after : typing.Optional[str]
            A cursor for use in pagination.

        before : typing.Optional[str]
            A cursor for use in pagination.

        name : typing.Optional[str]
            name filter

        created_at : typing.Optional[GetWorkspacesRequestCreatedAt]
            created_at filter (unix time in milliseconds).

        metadata : typing.Optional[typing.Dict[str, str]]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetWorkspacesResponseOne
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.workspace.list_workspaces()
        """
        _response = self._raw_client.list_workspaces(
            page_no=page_no,
            page_size=page_size,
            limit=limit,
            sort=sort,
            after=after,
            before=before,
            name=name,
            created_at=created_at,
            metadata=metadata,
            request_options=request_options,
        )
        return _response.data

    def create_a_workspace(
        self,
        *,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        updated_at: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Workspace:
        """
        Parameters
        ----------
        id : typing.Optional[str]

        name : typing.Optional[str]

        description : typing.Optional[str]

        metadata : typing.Optional[Metadata]

        created_at : typing.Optional[int]

        updated_at : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Workspace
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.workspace.create_a_workspace()
        """
        _response = self._raw_client.create_a_workspace(
            id=id,
            name=name,
            description=description,
            metadata=metadata,
            created_at=created_at,
            updated_at=updated_at,
            request_options=request_options,
        )
        return _response.data

    def retrieve_a_workspace(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Workspace:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Workspace
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.workspace.retrieve_a_workspace(
            id="id",
        )
        """
        _response = self._raw_client.retrieve_a_workspace(id, request_options=request_options)
        return _response.data

    def update_a_workspace(
        self,
        id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        updated_at: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Workspace:
        """
        Parameters
        ----------
        id_ : str

        id : typing.Optional[str]

        name : typing.Optional[str]

        description : typing.Optional[str]

        metadata : typing.Optional[Metadata]

        created_at : typing.Optional[int]

        updated_at : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Workspace
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.workspace.update_a_workspace(
            id_="id",
        )
        """
        _response = self._raw_client.update_a_workspace(
            id_,
            id=id,
            name=name,
            description=description,
            metadata=metadata,
            created_at=created_at,
            updated_at=updated_at,
            request_options=request_options,
        )
        return _response.data

    def delete_a_workspace(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.workspace.delete_a_workspace(
            id="id",
        )
        """
        _response = self._raw_client.delete_a_workspace(id, request_options=request_options)
        return _response.data


class AsyncWorkspaceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawWorkspaceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawWorkspaceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawWorkspaceClient
        """
        return self._raw_client

    async def list_workspaces(
        self,
        *,
        page_no: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        sort: typing.Optional[GetWorkspacesRequestSort] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        name: typing.Optional[str] = None,
        created_at: typing.Optional[GetWorkspacesRequestCreatedAt] = None,
        metadata: typing.Optional[typing.Dict[str, str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetWorkspacesResponseOne:
        """
        Parameters
        ----------
        page_no : typing.Optional[int]

        page_size : typing.Optional[int]

        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 1000, and the default is 20.

        sort : typing.Optional[GetWorkspacesRequestSort]
            Only id.asc and id.desc are supported.

        after : typing.Optional[str]
            A cursor for use in pagination.

        before : typing.Optional[str]
            A cursor for use in pagination.

        name : typing.Optional[str]
            name filter

        created_at : typing.Optional[GetWorkspacesRequestCreatedAt]
            created_at filter (unix time in milliseconds).

        metadata : typing.Optional[typing.Dict[str, str]]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetWorkspacesResponseOne
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.workspace.list_workspaces()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_workspaces(
            page_no=page_no,
            page_size=page_size,
            limit=limit,
            sort=sort,
            after=after,
            before=before,
            name=name,
            created_at=created_at,
            metadata=metadata,
            request_options=request_options,
        )
        return _response.data

    async def create_a_workspace(
        self,
        *,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        updated_at: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Workspace:
        """
        Parameters
        ----------
        id : typing.Optional[str]

        name : typing.Optional[str]

        description : typing.Optional[str]

        metadata : typing.Optional[Metadata]

        created_at : typing.Optional[int]

        updated_at : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Workspace
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.workspace.create_a_workspace()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_workspace(
            id=id,
            name=name,
            description=description,
            metadata=metadata,
            created_at=created_at,
            updated_at=updated_at,
            request_options=request_options,
        )
        return _response.data

    async def retrieve_a_workspace(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Workspace:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Workspace
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.workspace.retrieve_a_workspace(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retrieve_a_workspace(id, request_options=request_options)
        return _response.data

    async def update_a_workspace(
        self,
        id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        updated_at: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Workspace:
        """
        Parameters
        ----------
        id_ : str

        id : typing.Optional[str]

        name : typing.Optional[str]

        description : typing.Optional[str]

        metadata : typing.Optional[Metadata]

        created_at : typing.Optional[int]

        updated_at : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Workspace
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.workspace.update_a_workspace(
                id_="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_a_workspace(
            id_,
            id=id,
            name=name,
            description=description,
            metadata=metadata,
            created_at=created_at,
            updated_at=updated_at,
            request_options=request_options,
        )
        return _response.data

    async def delete_a_workspace(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.workspace.delete_a_workspace(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_a_workspace(id, request_options=request_options)
        return _response.data
