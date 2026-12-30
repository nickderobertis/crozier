

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.get_workspaces_ws_id_sources_request_created_at import GetWorkspacesWsIdSourcesRequestCreatedAt
from ..types.metadata import Metadata
from ..types.rate_limit import RateLimit
from ..types.source import Source
from ..types.source_config import SourceConfig
from ..types.source_type import SourceType
from .raw_client import AsyncRawSourceClient, RawSourceClient
from .types.get_workspaces_ws_id_sources_request_sort import GetWorkspacesWsIdSourcesRequestSort
from .types.get_workspaces_ws_id_sources_response_one import GetWorkspacesWsIdSourcesResponseOne


OMIT = typing.cast(typing.Any, ...)


class SourceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSourceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSourceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSourceClient
        """
        return self._raw_client

    def list_sources(
        self,
        ws_id: str,
        *,
        page_no: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        sort: typing.Optional[GetWorkspacesWsIdSourcesRequestSort] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        name: typing.Optional[str] = None,
        enabled: typing.Optional[bool] = None,
        created_at: typing.Optional[GetWorkspacesWsIdSourcesRequestCreatedAt] = None,
        metadata: typing.Optional[typing.Dict[str, str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetWorkspacesWsIdSourcesResponseOne:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        page_no : typing.Optional[int]

        page_size : typing.Optional[int]

        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 1000, and the default is 20.

        sort : typing.Optional[GetWorkspacesWsIdSourcesRequestSort]
            Only id.asc and id.desc are supported.

        after : typing.Optional[str]
            A cursor for use in pagination.

        before : typing.Optional[str]
            A cursor for use in pagination.

        name : typing.Optional[str]
            name filter

        enabled : typing.Optional[bool]
            enabled filter

        created_at : typing.Optional[GetWorkspacesWsIdSourcesRequestCreatedAt]
            created_at filter (unix time in milliseconds).

        metadata : typing.Optional[typing.Dict[str, str]]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetWorkspacesWsIdSourcesResponseOne
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.source.list_sources(
            ws_id="default",
        )
        """
        _response = self._raw_client.list_sources(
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
            request_options=request_options,
        )
        return _response.data

    def create_a_source(
        self,
        ws_id: str,
        *,
        config: SourceConfig,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        type: typing.Optional[SourceType] = OMIT,
        async_: typing.Optional[bool] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        rate_limit: typing.Optional[RateLimit] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        updated_at: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Source:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        config : SourceConfig

        id : typing.Optional[str]

        name : typing.Optional[str]

        enabled : typing.Optional[bool]

        type : typing.Optional[SourceType]

        async_ : typing.Optional[bool]
            Whether to ingest events asynchronously through the queue

        metadata : typing.Optional[Metadata]

        rate_limit : typing.Optional[RateLimit]

        created_at : typing.Optional[int]

        updated_at : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Source
            OK

        Examples
        --------
        from fern import FernApi, HttpSourceConfig, SourceConfig

        client = FernApi()
        client.source.create_a_source(
            ws_id="default",
            config=SourceConfig(
                http=HttpSourceConfig(),
            ),
        )
        """
        _response = self._raw_client.create_a_source(
            ws_id,
            config=config,
            id=id,
            name=name,
            enabled=enabled,
            type=type,
            async_=async_,
            metadata=metadata,
            rate_limit=rate_limit,
            created_at=created_at,
            updated_at=updated_at,
            request_options=request_options,
        )
        return _response.data

    def retrieve_a_source(
        self, ws_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Source:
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
        Source
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.source.retrieve_a_source(
            ws_id="default",
            id="id",
        )
        """
        _response = self._raw_client.retrieve_a_source(ws_id, id, request_options=request_options)
        return _response.data

    def update_a_source(
        self,
        ws_id: str,
        id_: str,
        *,
        config: SourceConfig,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        type: typing.Optional[SourceType] = OMIT,
        async_: typing.Optional[bool] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        rate_limit: typing.Optional[RateLimit] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        updated_at: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Source:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        id_ : str

        config : SourceConfig

        id : typing.Optional[str]

        name : typing.Optional[str]

        enabled : typing.Optional[bool]

        type : typing.Optional[SourceType]

        async_ : typing.Optional[bool]
            Whether to ingest events asynchronously through the queue

        metadata : typing.Optional[Metadata]

        rate_limit : typing.Optional[RateLimit]

        created_at : typing.Optional[int]

        updated_at : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Source
            OK

        Examples
        --------
        from fern import FernApi, HttpSourceConfig, SourceConfig

        client = FernApi()
        client.source.update_a_source(
            ws_id="default",
            id_="id",
            config=SourceConfig(
                http=HttpSourceConfig(),
            ),
        )
        """
        _response = self._raw_client.update_a_source(
            ws_id,
            id_,
            config=config,
            id=id,
            name=name,
            enabled=enabled,
            type=type,
            async_=async_,
            metadata=metadata,
            rate_limit=rate_limit,
            created_at=created_at,
            updated_at=updated_at,
            request_options=request_options,
        )
        return _response.data

    def delete_a_source(self, ws_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
        client.source.delete_a_source(
            ws_id="default",
            id="id",
        )
        """
        _response = self._raw_client.delete_a_source(ws_id, id, request_options=request_options)
        return _response.data


class AsyncSourceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSourceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSourceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSourceClient
        """
        return self._raw_client

    async def list_sources(
        self,
        ws_id: str,
        *,
        page_no: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        sort: typing.Optional[GetWorkspacesWsIdSourcesRequestSort] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        name: typing.Optional[str] = None,
        enabled: typing.Optional[bool] = None,
        created_at: typing.Optional[GetWorkspacesWsIdSourcesRequestCreatedAt] = None,
        metadata: typing.Optional[typing.Dict[str, str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetWorkspacesWsIdSourcesResponseOne:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        page_no : typing.Optional[int]

        page_size : typing.Optional[int]

        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 1000, and the default is 20.

        sort : typing.Optional[GetWorkspacesWsIdSourcesRequestSort]
            Only id.asc and id.desc are supported.

        after : typing.Optional[str]
            A cursor for use in pagination.

        before : typing.Optional[str]
            A cursor for use in pagination.

        name : typing.Optional[str]
            name filter

        enabled : typing.Optional[bool]
            enabled filter

        created_at : typing.Optional[GetWorkspacesWsIdSourcesRequestCreatedAt]
            created_at filter (unix time in milliseconds).

        metadata : typing.Optional[typing.Dict[str, str]]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetWorkspacesWsIdSourcesResponseOne
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.source.list_sources(
                ws_id="default",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_sources(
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
            request_options=request_options,
        )
        return _response.data

    async def create_a_source(
        self,
        ws_id: str,
        *,
        config: SourceConfig,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        type: typing.Optional[SourceType] = OMIT,
        async_: typing.Optional[bool] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        rate_limit: typing.Optional[RateLimit] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        updated_at: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Source:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        config : SourceConfig

        id : typing.Optional[str]

        name : typing.Optional[str]

        enabled : typing.Optional[bool]

        type : typing.Optional[SourceType]

        async_ : typing.Optional[bool]
            Whether to ingest events asynchronously through the queue

        metadata : typing.Optional[Metadata]

        rate_limit : typing.Optional[RateLimit]

        created_at : typing.Optional[int]

        updated_at : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Source
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, HttpSourceConfig, SourceConfig

        client = AsyncFernApi()


        async def main() -> None:
            await client.source.create_a_source(
                ws_id="default",
                config=SourceConfig(
                    http=HttpSourceConfig(),
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_source(
            ws_id,
            config=config,
            id=id,
            name=name,
            enabled=enabled,
            type=type,
            async_=async_,
            metadata=metadata,
            rate_limit=rate_limit,
            created_at=created_at,
            updated_at=updated_at,
            request_options=request_options,
        )
        return _response.data

    async def retrieve_a_source(
        self, ws_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Source:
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
        Source
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.source.retrieve_a_source(
                ws_id="default",
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retrieve_a_source(ws_id, id, request_options=request_options)
        return _response.data

    async def update_a_source(
        self,
        ws_id: str,
        id_: str,
        *,
        config: SourceConfig,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        type: typing.Optional[SourceType] = OMIT,
        async_: typing.Optional[bool] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        rate_limit: typing.Optional[RateLimit] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        updated_at: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Source:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        id_ : str

        config : SourceConfig

        id : typing.Optional[str]

        name : typing.Optional[str]

        enabled : typing.Optional[bool]

        type : typing.Optional[SourceType]

        async_ : typing.Optional[bool]
            Whether to ingest events asynchronously through the queue

        metadata : typing.Optional[Metadata]

        rate_limit : typing.Optional[RateLimit]

        created_at : typing.Optional[int]

        updated_at : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Source
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, HttpSourceConfig, SourceConfig

        client = AsyncFernApi()


        async def main() -> None:
            await client.source.update_a_source(
                ws_id="default",
                id_="id",
                config=SourceConfig(
                    http=HttpSourceConfig(),
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_a_source(
            ws_id,
            id_,
            config=config,
            id=id,
            name=name,
            enabled=enabled,
            type=type,
            async_=async_,
            metadata=metadata,
            rate_limit=rate_limit,
            created_at=created_at,
            updated_at=updated_at,
            request_options=request_options,
        )
        return _response.data

    async def delete_a_source(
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
            await client.source.delete_a_source(
                ws_id="default",
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_a_source(ws_id, id, request_options=request_options)
        return _response.data
