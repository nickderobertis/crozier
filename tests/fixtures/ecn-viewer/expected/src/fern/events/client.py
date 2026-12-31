

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.event_delete_response import EventDeleteResponse
from ..types.event_list_response import EventListResponse
from .raw_client import AsyncRawEventsClient, RawEventsClient


OMIT = typing.cast(typing.Any, ...)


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
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        start_time: typing.Optional[str] = None,
        end_time: typing.Optional[str] = None,
        endpoint_type: typing.Optional[str] = None,
        resource_type: typing.Optional[str] = None,
        status: typing.Optional[str] = None,
        method: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        actor_id: typing.Optional[str] = None,
        event_type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EventListResponse:
        """
        Retrieve audit events with optional filters and pagination.

        Parameters
        ----------
        limit : typing.Optional[int]
            Maximum number of events to return (default 200, max 1000)

        offset : typing.Optional[int]
            Number of events to skip before collecting results

        start_time : typing.Optional[str]
            Start of time range (Unix timestamp in ms or ISO 8601)

        end_time : typing.Optional[str]
            End of time range (Unix timestamp in ms or ISO 8601)

        endpoint_type : typing.Optional[str]
            Filter by endpoint type (agent or user)

        resource_type : typing.Optional[str]
            Filter by resource type (agent, microservice, etc.)

        status : typing.Optional[str]
            Filter by status (SUCCESS or FAILED)

        method : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by HTTP/WS method(s)

        actor_id : typing.Optional[str]
            Filter by actor identifier (username or fog UUID)

        event_type : typing.Optional[str]
            Filter by event type (HTTP, WS_CONNECT, WS_DISCONNECT)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EventListResponse
            Events list

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.events.list_events()
        """
        _response = self._raw_client.list_events(
            limit=limit,
            offset=offset,
            start_time=start_time,
            end_time=end_time,
            endpoint_type=endpoint_type,
            resource_type=resource_type,
            status=status,
            method=method,
            actor_id=actor_id,
            event_type=event_type,
            request_options=request_options,
        )
        return _response.data

    def delete_events(
        self, *, days: int, request_options: typing.Optional[RequestOptions] = None
    ) -> EventDeleteResponse:
        """
        Delete all events when `days` is 0, or delete events older than the provided number of days.

        Parameters
        ----------
        days : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EventDeleteResponse
            Deletion summary

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.events.delete_events(
            days=1,
        )
        """
        _response = self._raw_client.delete_events(days=days, request_options=request_options)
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
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        start_time: typing.Optional[str] = None,
        end_time: typing.Optional[str] = None,
        endpoint_type: typing.Optional[str] = None,
        resource_type: typing.Optional[str] = None,
        status: typing.Optional[str] = None,
        method: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        actor_id: typing.Optional[str] = None,
        event_type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EventListResponse:
        """
        Retrieve audit events with optional filters and pagination.

        Parameters
        ----------
        limit : typing.Optional[int]
            Maximum number of events to return (default 200, max 1000)

        offset : typing.Optional[int]
            Number of events to skip before collecting results

        start_time : typing.Optional[str]
            Start of time range (Unix timestamp in ms or ISO 8601)

        end_time : typing.Optional[str]
            End of time range (Unix timestamp in ms or ISO 8601)

        endpoint_type : typing.Optional[str]
            Filter by endpoint type (agent or user)

        resource_type : typing.Optional[str]
            Filter by resource type (agent, microservice, etc.)

        status : typing.Optional[str]
            Filter by status (SUCCESS or FAILED)

        method : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by HTTP/WS method(s)

        actor_id : typing.Optional[str]
            Filter by actor identifier (username or fog UUID)

        event_type : typing.Optional[str]
            Filter by event type (HTTP, WS_CONNECT, WS_DISCONNECT)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EventListResponse
            Events list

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
            limit=limit,
            offset=offset,
            start_time=start_time,
            end_time=end_time,
            endpoint_type=endpoint_type,
            resource_type=resource_type,
            status=status,
            method=method,
            actor_id=actor_id,
            event_type=event_type,
            request_options=request_options,
        )
        return _response.data

    async def delete_events(
        self, *, days: int, request_options: typing.Optional[RequestOptions] = None
    ) -> EventDeleteResponse:
        """
        Delete all events when `days` is 0, or delete events older than the provided number of days.

        Parameters
        ----------
        days : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EventDeleteResponse
            Deletion summary

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.events.delete_events(
                days=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_events(days=days, request_options=request_options)
        return _response.data
