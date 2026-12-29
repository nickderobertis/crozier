

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawEventsClient, RawEventsClient
from .types.get_api_v2namespaces_namespace_events_history_response import (
    GetApiV2NamespacesNamespaceEventsHistoryResponse,
)
from .types.get_api_v2namespaces_namespace_events_listeners_listener_id_response import (
    GetApiV2NamespacesNamespaceEventsListenersListenerIdResponse,
)
from .types.get_api_v2namespaces_namespace_events_listeners_response import (
    GetApiV2NamespacesNamespaceEventsListenersResponse,
)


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

    def broadcast_a_cloud_event_to_a_namespace(
        self,
        namespace: str,
        *,
        specversion: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        source: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        additional_properties: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        This endpoint allows you to broadcast a cloud event to a specific namespace using json encoding. Cloud events are a specification for describing event data in a common way. https://github.com/cloudevents/spec

        Parameters
        ----------
        namespace : str
            The namespace to which the cloud event will be broadcasted.

        specversion : typing.Optional[str]
            The version of the CloudEvents specification.

        id : typing.Optional[str]
            The unique identifier for the event.

        source : typing.Optional[str]
            The source of the event.

        type : typing.Optional[str]
            The type of the event.

        additional_properties : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.events.broadcast_a_cloud_event_to_a_namespace(
            namespace="namespace",
        )
        """
        _response = self._raw_client.broadcast_a_cloud_event_to_a_namespace(
            namespace,
            specversion=specversion,
            id=id,
            source=source,
            type=type,
            additional_properties=additional_properties,
            request_options=request_options,
        )
        return _response.data

    def retrieve_the_history_of_events_within_a_specific_namespace(
        self,
        namespace: str,
        *,
        before: typing.Optional[str] = None,
        created_before: typing.Optional[str] = None,
        created_after: typing.Optional[str] = None,
        received_before: typing.Optional[str] = None,
        received_after: typing.Optional[str] = None,
        event_contains: typing.Optional[str] = None,
        type_contains: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetApiV2NamespacesNamespaceEventsHistoryResponse:
        """
        This endpoint allows you to retrieve the history of events within the specified namespace. You can filter events based on various criteria such as creation time, reception time, event type, and text contained in the event.

        Parameters
        ----------
        namespace : str
            The namespace for which to retrieve event history.

        before : typing.Optional[str]
            Retrieve events created before the specified timestamp.

        created_before : typing.Optional[str]
            Retrieve events created before a specific timestamp.

        created_after : typing.Optional[str]
            Retrieve events created after a specific timestamp.

        received_before : typing.Optional[str]
            Retrieve events received before a specific timestamp.

        received_after : typing.Optional[str]
            Retrieve events received after a specific timestamp.

        event_contains : typing.Optional[str]
            Retrieve events containing specific text.

        type_contains : typing.Optional[str]
            Retrieve events containing specific type.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2NamespacesNamespaceEventsHistoryResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.events.retrieve_the_history_of_events_within_a_specific_namespace(
            namespace="namespace",
        )
        """
        _response = self._raw_client.retrieve_the_history_of_events_within_a_specific_namespace(
            namespace,
            before=before,
            created_before=created_before,
            created_after=created_after,
            received_before=received_before,
            received_after=received_after,
            event_contains=event_contains,
            type_contains=type_contains,
            request_options=request_options,
        )
        return _response.data

    def replay_a_event_from_the_event_history(
        self, namespace: str, event_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        This endpoint allows to replay a event from the event-history.

        Parameters
        ----------
        namespace : str
            The namespace to from which the cloud event has to be replayed.

        event_id : str
            The event-id of the cloud event.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.events.replay_a_event_from_the_event_history(
            namespace="namespace",
            event_id="eventID",
        )
        """
        _response = self._raw_client.replay_a_event_from_the_event_history(
            namespace, event_id, request_options=request_options
        )
        return _response.data

    def api_for_sse_streaming_of_incoming_events_stating_the_systems_current_time(
        self,
        namespace: str,
        *,
        created_before: typing.Optional[str] = None,
        created_after: typing.Optional[str] = None,
        received_before: typing.Optional[str] = None,
        received_after: typing.Optional[str] = None,
        event_contains: typing.Optional[str] = None,
        type_contains: typing.Optional[str] = None,
        last_event_id: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[typing.Any]:
        """
        Parameters
        ----------
        namespace : str

        created_before : typing.Optional[str]
            Retrieve events created before a specific timestamp.

        created_after : typing.Optional[str]
            Retrieve events created after a specific timestamp.

        received_before : typing.Optional[str]
            Retrieve events received before a specific timestamp.

        received_after : typing.Optional[str]
            Retrieve events received after a specific timestamp.

        event_contains : typing.Optional[str]
            Retrieve events containing specific text.

        type_contains : typing.Optional[str]
            Retrieve events containing specific type.

        last_event_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.Iterator[typing.Any]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        response = client.events.api_for_sse_streaming_of_incoming_events_stating_the_systems_current_time(
            namespace="namespace",
        )
        for chunk in response:
            yield chunk
        """
        with self._raw_client.api_for_sse_streaming_of_incoming_events_stating_the_systems_current_time(
            namespace,
            created_before=created_before,
            created_after=created_after,
            received_before=received_before,
            received_after=received_after,
            event_contains=event_contains,
            type_contains=type_contains,
            last_event_id=last_event_id,
            request_options=request_options,
        ) as r:
            yield from r.data

    def retrieve_a_list_of_event_listeners_within_a_specific_namespace(
        self, namespace: str, *, limit: int, offset: int, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2NamespacesNamespaceEventsListenersResponse:
        """
        This endpoint retrieves a list of the last 200 event listeners configured within the specified namespace. Event listeners are entities that listen for specific events within a workflow environment, allowing for event-driven architecture.

        Parameters
        ----------
        namespace : str
            The namespace for which to retrieve event listeners.

        limit : int

        offset : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2NamespacesNamespaceEventsListenersResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.events.retrieve_a_list_of_event_listeners_within_a_specific_namespace(
            namespace="namespace",
            limit=1,
            offset=1,
        )
        """
        _response = self._raw_client.retrieve_a_list_of_event_listeners_within_a_specific_namespace(
            namespace, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def retrieve_details_of_an_individual_event_listener_within_a_namespace(
        self, namespace: str, listener_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2NamespacesNamespaceEventsListenersListenerIdResponse:
        """
        This endpoint retrieves details of an individual event listener identified by the provided listener ID within the specified namespace. Event listeners are entities configured to listen for specific events within a workflow environment, facilitating event-driven interactions.

        Parameters
        ----------
        namespace : str

        listener_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2NamespacesNamespaceEventsListenersListenerIdResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.events.retrieve_details_of_an_individual_event_listener_within_a_namespace(
            namespace="namespace",
            listener_id="listenerID",
        )
        """
        _response = self._raw_client.retrieve_details_of_an_individual_event_listener_within_a_namespace(
            namespace, listener_id, request_options=request_options
        )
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

    async def broadcast_a_cloud_event_to_a_namespace(
        self,
        namespace: str,
        *,
        specversion: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        source: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        additional_properties: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        This endpoint allows you to broadcast a cloud event to a specific namespace using json encoding. Cloud events are a specification for describing event data in a common way. https://github.com/cloudevents/spec

        Parameters
        ----------
        namespace : str
            The namespace to which the cloud event will be broadcasted.

        specversion : typing.Optional[str]
            The version of the CloudEvents specification.

        id : typing.Optional[str]
            The unique identifier for the event.

        source : typing.Optional[str]
            The source of the event.

        type : typing.Optional[str]
            The type of the event.

        additional_properties : typing.Optional[typing.Dict[str, typing.Any]]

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
            await client.events.broadcast_a_cloud_event_to_a_namespace(
                namespace="namespace",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.broadcast_a_cloud_event_to_a_namespace(
            namespace,
            specversion=specversion,
            id=id,
            source=source,
            type=type,
            additional_properties=additional_properties,
            request_options=request_options,
        )
        return _response.data

    async def retrieve_the_history_of_events_within_a_specific_namespace(
        self,
        namespace: str,
        *,
        before: typing.Optional[str] = None,
        created_before: typing.Optional[str] = None,
        created_after: typing.Optional[str] = None,
        received_before: typing.Optional[str] = None,
        received_after: typing.Optional[str] = None,
        event_contains: typing.Optional[str] = None,
        type_contains: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetApiV2NamespacesNamespaceEventsHistoryResponse:
        """
        This endpoint allows you to retrieve the history of events within the specified namespace. You can filter events based on various criteria such as creation time, reception time, event type, and text contained in the event.

        Parameters
        ----------
        namespace : str
            The namespace for which to retrieve event history.

        before : typing.Optional[str]
            Retrieve events created before the specified timestamp.

        created_before : typing.Optional[str]
            Retrieve events created before a specific timestamp.

        created_after : typing.Optional[str]
            Retrieve events created after a specific timestamp.

        received_before : typing.Optional[str]
            Retrieve events received before a specific timestamp.

        received_after : typing.Optional[str]
            Retrieve events received after a specific timestamp.

        event_contains : typing.Optional[str]
            Retrieve events containing specific text.

        type_contains : typing.Optional[str]
            Retrieve events containing specific type.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2NamespacesNamespaceEventsHistoryResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.events.retrieve_the_history_of_events_within_a_specific_namespace(
                namespace="namespace",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retrieve_the_history_of_events_within_a_specific_namespace(
            namespace,
            before=before,
            created_before=created_before,
            created_after=created_after,
            received_before=received_before,
            received_after=received_after,
            event_contains=event_contains,
            type_contains=type_contains,
            request_options=request_options,
        )
        return _response.data

    async def replay_a_event_from_the_event_history(
        self, namespace: str, event_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        This endpoint allows to replay a event from the event-history.

        Parameters
        ----------
        namespace : str
            The namespace to from which the cloud event has to be replayed.

        event_id : str
            The event-id of the cloud event.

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
            await client.events.replay_a_event_from_the_event_history(
                namespace="namespace",
                event_id="eventID",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.replay_a_event_from_the_event_history(
            namespace, event_id, request_options=request_options
        )
        return _response.data

    async def api_for_sse_streaming_of_incoming_events_stating_the_systems_current_time(
        self,
        namespace: str,
        *,
        created_before: typing.Optional[str] = None,
        created_after: typing.Optional[str] = None,
        received_before: typing.Optional[str] = None,
        received_after: typing.Optional[str] = None,
        event_contains: typing.Optional[str] = None,
        type_contains: typing.Optional[str] = None,
        last_event_id: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[typing.Any]:
        """
        Parameters
        ----------
        namespace : str

        created_before : typing.Optional[str]
            Retrieve events created before a specific timestamp.

        created_after : typing.Optional[str]
            Retrieve events created after a specific timestamp.

        received_before : typing.Optional[str]
            Retrieve events received before a specific timestamp.

        received_after : typing.Optional[str]
            Retrieve events received after a specific timestamp.

        event_contains : typing.Optional[str]
            Retrieve events containing specific text.

        type_contains : typing.Optional[str]
            Retrieve events containing specific type.

        last_event_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.AsyncIterator[typing.Any]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            response = client.events.api_for_sse_streaming_of_incoming_events_stating_the_systems_current_time(
                namespace="namespace",
            )
            async for chunk in response:
                yield chunk


        asyncio.run(main())
        """
        async with self._raw_client.api_for_sse_streaming_of_incoming_events_stating_the_systems_current_time(
            namespace,
            created_before=created_before,
            created_after=created_after,
            received_before=received_before,
            received_after=received_after,
            event_contains=event_contains,
            type_contains=type_contains,
            last_event_id=last_event_id,
            request_options=request_options,
        ) as r:
            async for _chunk in r.data:
                yield _chunk

    async def retrieve_a_list_of_event_listeners_within_a_specific_namespace(
        self, namespace: str, *, limit: int, offset: int, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2NamespacesNamespaceEventsListenersResponse:
        """
        This endpoint retrieves a list of the last 200 event listeners configured within the specified namespace. Event listeners are entities that listen for specific events within a workflow environment, allowing for event-driven architecture.

        Parameters
        ----------
        namespace : str
            The namespace for which to retrieve event listeners.

        limit : int

        offset : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2NamespacesNamespaceEventsListenersResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.events.retrieve_a_list_of_event_listeners_within_a_specific_namespace(
                namespace="namespace",
                limit=1,
                offset=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retrieve_a_list_of_event_listeners_within_a_specific_namespace(
            namespace, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def retrieve_details_of_an_individual_event_listener_within_a_namespace(
        self, namespace: str, listener_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2NamespacesNamespaceEventsListenersListenerIdResponse:
        """
        This endpoint retrieves details of an individual event listener identified by the provided listener ID within the specified namespace. Event listeners are entities configured to listen for specific events within a workflow environment, facilitating event-driven interactions.

        Parameters
        ----------
        namespace : str

        listener_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2NamespacesNamespaceEventsListenersListenerIdResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.events.retrieve_details_of_an_individual_event_listener_within_a_namespace(
                namespace="namespace",
                listener_id="listenerID",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retrieve_details_of_an_individual_event_listener_within_a_namespace(
            namespace, listener_id, request_options=request_options
        )
        return _response.data
