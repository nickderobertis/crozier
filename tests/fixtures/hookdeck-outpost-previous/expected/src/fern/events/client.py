

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.event import Event
from ..types.event_paginated_result import EventPaginatedResult
from ..types.operator import Operator
from .raw_client import AsyncRawEventsClient, RawEventsClient
from .types.list_events_request_dir import ListEventsRequestDir
from .types.list_events_request_order_by import ListEventsRequestOrderBy


class EventsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawEventsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawEventsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawEventsClient
        """
        return self._raw_client

    def list_events(
        self,
        *,
        id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        tenant_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        destination_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        topic: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        time: typing.Optional[Operator] = None,
        limit: typing.Optional[int] = None,
        next: typing.Optional[str] = None,
        prev: typing.Optional[str] = None,
        order_by: typing.Optional[ListEventsRequestOrderBy] = None,
        dir: typing.Optional[ListEventsRequestDir] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EventPaginatedResult:
        """
        Retrieves a list of events.

        When authenticated with a Tenant JWT, returns only events belonging to that tenant.
        When authenticated with Admin API Key, returns events across all tenants. Use `tenant_id` query parameter to filter by tenant.

        Parameters
        ----------
        id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter events by ID(s). Use bracket notation for multiple values (e.g., `id[0]=abc&id[1]=def`).

        tenant_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter events by tenant ID(s). Use bracket notation for multiple values (e.g., `tenant_id[0]=t1&tenant_id[1]=t2`).
            When authenticated with a Tenant JWT, this parameter is ignored and the JWT's tenant is used.
            If not provided with API key auth, returns events from all tenants.

        destination_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter events by matched destination ID(s). Returns events that were routed to the specified destination(s). Use bracket notation for multiple values (e.g., `destination_id[0]=d1&destination_id[1]=d2`).

        topic : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter events by topic(s). Use bracket notation for multiple values (e.g., `topic[0]=user.created&topic[1]=user.updated`).

        time : typing.Optional[Operator]
            Filter events by time range using comparison operators.

        limit : typing.Optional[int]
            Number of items per page (default 100, max 1000).

        next : typing.Optional[str]
            Cursor for next page of results.

        prev : typing.Optional[str]
            Cursor for previous page of results.

        order_by : typing.Optional[ListEventsRequestOrderBy]
            Field to sort by.

        dir : typing.Optional[ListEventsRequestDir]
            Sort direction.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EventPaginatedResult
            A paginated list of events.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.events.list_events()
        """
        _response = self._raw_client.list_events(
            id=id,
            tenant_id=tenant_id,
            destination_id=destination_id,
            topic=topic,
            time=time,
            limit=limit,
            next=next,
            prev=prev,
            order_by=order_by,
            dir=dir,
            request_options=request_options,
        )
        return _response.data

    def get_event(
        self,
        event_id: str,
        *,
        tenant_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Event:
        """
        Retrieves details for a specific event.

        When authenticated with a Tenant JWT, only events belonging to that tenant can be accessed.
        When authenticated with Admin API Key, events from any tenant can be accessed.

        Parameters
        ----------
        event_id : str
            The ID of the event.

        tenant_id : typing.Optional[str]
            Filter by tenant ID. Returns 404 if the event does not belong to the specified tenant. Ignored when using Tenant JWT authentication.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Event
            Event details.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.events.get_event(
            event_id="event_id",
        )
        """
        _response = self._raw_client.get_event(event_id, tenant_id=tenant_id, request_options=request_options)
        return _response.data


class AsyncEventsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawEventsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawEventsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawEventsClient
        """
        return self._raw_client

    async def list_events(
        self,
        *,
        id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        tenant_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        destination_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        topic: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        time: typing.Optional[Operator] = None,
        limit: typing.Optional[int] = None,
        next: typing.Optional[str] = None,
        prev: typing.Optional[str] = None,
        order_by: typing.Optional[ListEventsRequestOrderBy] = None,
        dir: typing.Optional[ListEventsRequestDir] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EventPaginatedResult:
        """
        Retrieves a list of events.

        When authenticated with a Tenant JWT, returns only events belonging to that tenant.
        When authenticated with Admin API Key, returns events across all tenants. Use `tenant_id` query parameter to filter by tenant.

        Parameters
        ----------
        id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter events by ID(s). Use bracket notation for multiple values (e.g., `id[0]=abc&id[1]=def`).

        tenant_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter events by tenant ID(s). Use bracket notation for multiple values (e.g., `tenant_id[0]=t1&tenant_id[1]=t2`).
            When authenticated with a Tenant JWT, this parameter is ignored and the JWT's tenant is used.
            If not provided with API key auth, returns events from all tenants.

        destination_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter events by matched destination ID(s). Returns events that were routed to the specified destination(s). Use bracket notation for multiple values (e.g., `destination_id[0]=d1&destination_id[1]=d2`).

        topic : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter events by topic(s). Use bracket notation for multiple values (e.g., `topic[0]=user.created&topic[1]=user.updated`).

        time : typing.Optional[Operator]
            Filter events by time range using comparison operators.

        limit : typing.Optional[int]
            Number of items per page (default 100, max 1000).

        next : typing.Optional[str]
            Cursor for next page of results.

        prev : typing.Optional[str]
            Cursor for previous page of results.

        order_by : typing.Optional[ListEventsRequestOrderBy]
            Field to sort by.

        dir : typing.Optional[ListEventsRequestDir]
            Sort direction.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EventPaginatedResult
            A paginated list of events.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.events.list_events()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_events(
            id=id,
            tenant_id=tenant_id,
            destination_id=destination_id,
            topic=topic,
            time=time,
            limit=limit,
            next=next,
            prev=prev,
            order_by=order_by,
            dir=dir,
            request_options=request_options,
        )
        return _response.data

    async def get_event(
        self,
        event_id: str,
        *,
        tenant_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Event:
        """
        Retrieves details for a specific event.

        When authenticated with a Tenant JWT, only events belonging to that tenant can be accessed.
        When authenticated with Admin API Key, events from any tenant can be accessed.

        Parameters
        ----------
        event_id : str
            The ID of the event.

        tenant_id : typing.Optional[str]
            Filter by tenant ID. Returns 404 if the event does not belong to the specified tenant. Ignored when using Tenant JWT authentication.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Event
            Event details.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.events.get_event(
                event_id="event_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_event(event_id, tenant_id=tenant_id, request_options=request_options)
        return _response.data
