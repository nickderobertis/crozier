

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.get_workspaces_ws_id_plugins_request_created_at import GetWorkspacesWsIdPluginsRequestCreatedAt
from ..types.metadata import Metadata
from ..types.plugin import Plugin
from .raw_client import AsyncRawPluginClient, RawPluginClient
from .types.get_workspaces_ws_id_plugins_request_sort import GetWorkspacesWsIdPluginsRequestSort
from .types.get_workspaces_ws_id_plugins_response_one import GetWorkspacesWsIdPluginsResponseOne


OMIT = typing.cast(typing.Any, ...)


class PluginClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPluginClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPluginClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPluginClient
        """
        return self._raw_client

    def list_plugins(
        self,
        ws_id: str,
        *,
        page_no: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        sort: typing.Optional[GetWorkspacesWsIdPluginsRequestSort] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        name: typing.Optional[str] = None,
        enabled: typing.Optional[bool] = None,
        created_at: typing.Optional[GetWorkspacesWsIdPluginsRequestCreatedAt] = None,
        metadata: typing.Optional[typing.Dict[str, str]] = None,
        endpoint_id: typing.Optional[str] = None,
        source_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetWorkspacesWsIdPluginsResponseOne:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        page_no : typing.Optional[int]

        page_size : typing.Optional[int]

        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 1000, and the default is 20.

        sort : typing.Optional[GetWorkspacesWsIdPluginsRequestSort]
            Only id.asc and id.desc are supported.

        after : typing.Optional[str]
            A cursor for use in pagination.

        before : typing.Optional[str]
            A cursor for use in pagination.

        name : typing.Optional[str]
            name filter

        enabled : typing.Optional[bool]
            enabled filter

        created_at : typing.Optional[GetWorkspacesWsIdPluginsRequestCreatedAt]
            created_at filter (unix time in milliseconds).

        metadata : typing.Optional[typing.Dict[str, str]]


        endpoint_id : typing.Optional[str]
            endpoint_id filter

        source_id : typing.Optional[str]
            source_id filter

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetWorkspacesWsIdPluginsResponseOne
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.plugin.list_plugins(
            ws_id="default",
        )
        """
        _response = self._raw_client.list_plugins(
            ws_id,
            page_no=page_no,
            page_size=page_size,
            limit=limit,
            sort=sort,
            after=after,
            before=before,
            name=name,
            enabled=enabled,
            created_at=created_at,
            metadata=metadata,
            endpoint_id=endpoint_id,
            source_id=source_id,
            request_options=request_options,
        )
        return _response.data

    def create_a_plugin(
        self,
        ws_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        endpoint_id: typing.Optional[str] = OMIT,
        source_id: typing.Optional[str] = OMIT,
        config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        updated_at: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Plugin:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        id : typing.Optional[str]

        name : typing.Optional[str]

        enabled : typing.Optional[bool]

        endpoint_id : typing.Optional[str]

        source_id : typing.Optional[str]

        config : typing.Optional[typing.Dict[str, typing.Any]]

        metadata : typing.Optional[Metadata]

        created_at : typing.Optional[int]

        updated_at : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Plugin
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.plugin.create_a_plugin(
            ws_id="default",
        )
        """
        _response = self._raw_client.create_a_plugin(
            ws_id,
            id=id,
            name=name,
            enabled=enabled,
            endpoint_id=endpoint_id,
            source_id=source_id,
            config=config,
            metadata=metadata,
            created_at=created_at,
            updated_at=updated_at,
            request_options=request_options,
        )
        return _response.data

    def retrieve_a_plugin(
        self, ws_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Plugin:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Plugin
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.plugin.retrieve_a_plugin(
            ws_id="default",
            id="id",
        )
        """
        _response = self._raw_client.retrieve_a_plugin(ws_id, id, request_options=request_options)
        return _response.data

    def update_a_plugin(
        self,
        ws_id: str,
        id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        endpoint_id: typing.Optional[str] = OMIT,
        source_id: typing.Optional[str] = OMIT,
        config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        updated_at: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Plugin:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        id_ : str

        id : typing.Optional[str]

        name : typing.Optional[str]

        enabled : typing.Optional[bool]

        endpoint_id : typing.Optional[str]

        source_id : typing.Optional[str]

        config : typing.Optional[typing.Dict[str, typing.Any]]

        metadata : typing.Optional[Metadata]

        created_at : typing.Optional[int]

        updated_at : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Plugin
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.plugin.update_a_plugin(
            ws_id="default",
            id_="id",
        )
        """
        _response = self._raw_client.update_a_plugin(
            ws_id,
            id_,
            id=id,
            name=name,
            enabled=enabled,
            endpoint_id=endpoint_id,
            source_id=source_id,
            config=config,
            metadata=metadata,
            created_at=created_at,
            updated_at=updated_at,
            request_options=request_options,
        )
        return _response.data

    def delete_a_plugin(self, ws_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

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
        client.plugin.delete_a_plugin(
            ws_id="default",
            id="id",
        )
        """
        _response = self._raw_client.delete_a_plugin(ws_id, id, request_options=request_options)
        return _response.data


class AsyncPluginClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPluginClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPluginClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPluginClient
        """
        return self._raw_client

    async def list_plugins(
        self,
        ws_id: str,
        *,
        page_no: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        sort: typing.Optional[GetWorkspacesWsIdPluginsRequestSort] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        name: typing.Optional[str] = None,
        enabled: typing.Optional[bool] = None,
        created_at: typing.Optional[GetWorkspacesWsIdPluginsRequestCreatedAt] = None,
        metadata: typing.Optional[typing.Dict[str, str]] = None,
        endpoint_id: typing.Optional[str] = None,
        source_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetWorkspacesWsIdPluginsResponseOne:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        page_no : typing.Optional[int]

        page_size : typing.Optional[int]

        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 1000, and the default is 20.

        sort : typing.Optional[GetWorkspacesWsIdPluginsRequestSort]
            Only id.asc and id.desc are supported.

        after : typing.Optional[str]
            A cursor for use in pagination.

        before : typing.Optional[str]
            A cursor for use in pagination.

        name : typing.Optional[str]
            name filter

        enabled : typing.Optional[bool]
            enabled filter

        created_at : typing.Optional[GetWorkspacesWsIdPluginsRequestCreatedAt]
            created_at filter (unix time in milliseconds).

        metadata : typing.Optional[typing.Dict[str, str]]


        endpoint_id : typing.Optional[str]
            endpoint_id filter

        source_id : typing.Optional[str]
            source_id filter

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetWorkspacesWsIdPluginsResponseOne
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.plugin.list_plugins(
                ws_id="default",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_plugins(
            ws_id,
            page_no=page_no,
            page_size=page_size,
            limit=limit,
            sort=sort,
            after=after,
            before=before,
            name=name,
            enabled=enabled,
            created_at=created_at,
            metadata=metadata,
            endpoint_id=endpoint_id,
            source_id=source_id,
            request_options=request_options,
        )
        return _response.data

    async def create_a_plugin(
        self,
        ws_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        endpoint_id: typing.Optional[str] = OMIT,
        source_id: typing.Optional[str] = OMIT,
        config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        updated_at: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Plugin:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        id : typing.Optional[str]

        name : typing.Optional[str]

        enabled : typing.Optional[bool]

        endpoint_id : typing.Optional[str]

        source_id : typing.Optional[str]

        config : typing.Optional[typing.Dict[str, typing.Any]]

        metadata : typing.Optional[Metadata]

        created_at : typing.Optional[int]

        updated_at : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Plugin
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.plugin.create_a_plugin(
                ws_id="default",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_plugin(
            ws_id,
            id=id,
            name=name,
            enabled=enabled,
            endpoint_id=endpoint_id,
            source_id=source_id,
            config=config,
            metadata=metadata,
            created_at=created_at,
            updated_at=updated_at,
            request_options=request_options,
        )
        return _response.data

    async def retrieve_a_plugin(
        self, ws_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Plugin:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Plugin
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.plugin.retrieve_a_plugin(
                ws_id="default",
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retrieve_a_plugin(ws_id, id, request_options=request_options)
        return _response.data

    async def update_a_plugin(
        self,
        ws_id: str,
        id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        endpoint_id: typing.Optional[str] = OMIT,
        source_id: typing.Optional[str] = OMIT,
        config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        updated_at: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Plugin:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        id_ : str

        id : typing.Optional[str]

        name : typing.Optional[str]

        enabled : typing.Optional[bool]

        endpoint_id : typing.Optional[str]

        source_id : typing.Optional[str]

        config : typing.Optional[typing.Dict[str, typing.Any]]

        metadata : typing.Optional[Metadata]

        created_at : typing.Optional[int]

        updated_at : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Plugin
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.plugin.update_a_plugin(
                ws_id="default",
                id_="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_a_plugin(
            ws_id,
            id_,
            id=id,
            name=name,
            enabled=enabled,
            endpoint_id=endpoint_id,
            source_id=source_id,
            config=config,
            metadata=metadata,
            created_at=created_at,
            updated_at=updated_at,
            request_options=request_options,
        )
        return _response.data

    async def delete_a_plugin(
        self, ws_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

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
            await client.plugin.delete_a_plugin(
                ws_id="default",
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_a_plugin(ws_id, id, request_options=request_options)
        return _response.data
