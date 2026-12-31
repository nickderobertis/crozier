

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.event import Event
from ..types.get_workspaces_ws_id_events_request_created_at import GetWorkspacesWsIdEventsRequestCreatedAt
from ..types.get_workspaces_ws_id_events_request_ingested_at import GetWorkspacesWsIdEventsRequestIngestedAt
from .raw_client import AsyncRawEventClient, RawEventClient
from .types.get_workspaces_ws_id_events_request_sort import GetWorkspacesWsIdEventsRequestSort
from .types.get_workspaces_ws_id_events_response_one import GetWorkspacesWsIdEventsResponseOne


OMIT = typing.cast(typing.Any, ...)


class EventClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawEventClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawEventClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawEventClient
        """
        return self._raw_client

    def list_events(
        self,
        ws_id: str,
        *,
        page_no: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        sort: typing.Optional[GetWorkspacesWsIdEventsRequestSort] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        created_at: typing.Optional[GetWorkspacesWsIdEventsRequestCreatedAt] = None,
        event_type: typing.Optional[str] = None,
        unique_id: typing.Optional[str] = None,
        ingested_at: typing.Optional[GetWorkspacesWsIdEventsRequestIngestedAt] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetWorkspacesWsIdEventsResponseOne:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        page_no : typing.Optional[int]

        page_size : typing.Optional[int]

        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 1000, and the default is 20.

        sort : typing.Optional[GetWorkspacesWsIdEventsRequestSort]
            Only id.asc and id.desc are supported.

        after : typing.Optional[str]
            A cursor for use in pagination.

        before : typing.Optional[str]
            A cursor for use in pagination.

        created_at : typing.Optional[GetWorkspacesWsIdEventsRequestCreatedAt]
            created_at filter (unix time in milliseconds).

        event_type : typing.Optional[str]
            event_type filter

        unique_id : typing.Optional[str]
            unique_id filter

        ingested_at : typing.Optional[GetWorkspacesWsIdEventsRequestIngestedAt]
            ingested_at filter (unix time in milliseconds).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetWorkspacesWsIdEventsResponseOne
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.event.list_events(
            ws_id="default",
        )
        """
        _response = self._raw_client.list_events(
            ws_id,
            page_no=page_no,
            page_size=page_size,
            limit=limit,
            sort=sort,
            after=after,
            before=before,
            created_at=created_at,
            event_type=event_type,
            unique_id=unique_id,
            ingested_at=ingested_at,
            request_options=request_options,
        )
        return _response.data

    def create_an_event(
        self,
        ws_id: str,
        *,
        event_type: str,
        data: typing.Dict[str, typing.Any],
        id: typing.Optional[str] = OMIT,
        ingested_at: typing.Optional[int] = OMIT,
        unique_id: typing.Optional[str] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        updated_at: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Event:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        event_type : str

        data : typing.Dict[str, typing.Any]

        id : typing.Optional[str]

        ingested_at : typing.Optional[int]
            The time the event was ingested

        unique_id : typing.Optional[str]
            The unique id used to de-duplication

        created_at : typing.Optional[int]

        updated_at : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Event
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.event.create_an_event(
            ws_id="default",
            event_type="event_type",
            data={"key": "value"},
        )
        """
        _response = self._raw_client.create_an_event(
            ws_id,
            event_type=event_type,
            data=data,
            id=id,
            ingested_at=ingested_at,
            unique_id=unique_id,
            created_at=created_at,
            updated_at=updated_at,
            request_options=request_options,
        )
        return _response.data

    def retrieve_an_event(
        self, ws_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Event:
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
        Event
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.event.retrieve_an_event(
            ws_id="default",
            id="id",
        )
        """
        _response = self._raw_client.retrieve_an_event(ws_id, id, request_options=request_options)
        return _response.data

    def manually_retry_an_event(
        self, ws_id: str, id: str, *, endpoint_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        id : str

        endpoint_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.event.manually_retry_an_event(
            ws_id="default",
            id="id",
            endpoint_id="endpoint_id",
        )
        """
        _response = self._raw_client.manually_retry_an_event(
            ws_id, id, endpoint_id=endpoint_id, request_options=request_options
        )
        return _response.data


class AsyncEventClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawEventClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawEventClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawEventClient
        """
        return self._raw_client

    async def list_events(
        self,
        ws_id: str,
        *,
        page_no: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        sort: typing.Optional[GetWorkspacesWsIdEventsRequestSort] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        created_at: typing.Optional[GetWorkspacesWsIdEventsRequestCreatedAt] = None,
        event_type: typing.Optional[str] = None,
        unique_id: typing.Optional[str] = None,
        ingested_at: typing.Optional[GetWorkspacesWsIdEventsRequestIngestedAt] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetWorkspacesWsIdEventsResponseOne:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        page_no : typing.Optional[int]

        page_size : typing.Optional[int]

        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 1000, and the default is 20.

        sort : typing.Optional[GetWorkspacesWsIdEventsRequestSort]
            Only id.asc and id.desc are supported.

        after : typing.Optional[str]
            A cursor for use in pagination.

        before : typing.Optional[str]
            A cursor for use in pagination.

        created_at : typing.Optional[GetWorkspacesWsIdEventsRequestCreatedAt]
            created_at filter (unix time in milliseconds).

        event_type : typing.Optional[str]
            event_type filter

        unique_id : typing.Optional[str]
            unique_id filter

        ingested_at : typing.Optional[GetWorkspacesWsIdEventsRequestIngestedAt]
            ingested_at filter (unix time in milliseconds).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetWorkspacesWsIdEventsResponseOne
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.event.list_events(
                ws_id="default",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_events(
            ws_id,
            page_no=page_no,
            page_size=page_size,
            limit=limit,
            sort=sort,
            after=after,
            before=before,
            created_at=created_at,
            event_type=event_type,
            unique_id=unique_id,
            ingested_at=ingested_at,
            request_options=request_options,
        )
        return _response.data

    async def create_an_event(
        self,
        ws_id: str,
        *,
        event_type: str,
        data: typing.Dict[str, typing.Any],
        id: typing.Optional[str] = OMIT,
        ingested_at: typing.Optional[int] = OMIT,
        unique_id: typing.Optional[str] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        updated_at: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Event:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        event_type : str

        data : typing.Dict[str, typing.Any]

        id : typing.Optional[str]

        ingested_at : typing.Optional[int]
            The time the event was ingested

        unique_id : typing.Optional[str]
            The unique id used to de-duplication

        created_at : typing.Optional[int]

        updated_at : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Event
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.event.create_an_event(
                ws_id="default",
                event_type="event_type",
                data={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_an_event(
            ws_id,
            event_type=event_type,
            data=data,
            id=id,
            ingested_at=ingested_at,
            unique_id=unique_id,
            created_at=created_at,
            updated_at=updated_at,
            request_options=request_options,
        )
        return _response.data

    async def retrieve_an_event(
        self, ws_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Event:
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
        Event
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.event.retrieve_an_event(
                ws_id="default",
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retrieve_an_event(ws_id, id, request_options=request_options)
        return _response.data

    async def manually_retry_an_event(
        self, ws_id: str, id: str, *, endpoint_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        id : str

        endpoint_id : str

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
            await client.event.manually_retry_an_event(
                ws_id="default",
                id="id",
                endpoint_id="endpoint_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.manually_retry_an_event(
            ws_id, id, endpoint_id=endpoint_id, request_options=request_options
        )
        return _response.data
