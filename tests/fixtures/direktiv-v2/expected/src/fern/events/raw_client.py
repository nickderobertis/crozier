

import contextlib
import typing
from json.decoder import JSONDecodeError
from logging import error, warning

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.http_sse._api import EventSource
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as, parse_sse_obj
from ..core.request_options import RequestOptions
from .types.get_api_v2namespaces_namespace_events_history_response import (
    GetApiV2NamespacesNamespaceEventsHistoryResponse,
)
from .types.get_api_v2namespaces_namespace_events_listeners_listener_id_response import (
    GetApiV2NamespacesNamespaceEventsListenersListenerIdResponse,
)
from .types.get_api_v2namespaces_namespace_events_listeners_response import (
    GetApiV2NamespacesNamespaceEventsListenersResponse,
)
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawEventsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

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
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v2/namespaces/{encode_path_param(namespace)}/events/broadcast",
            method="POST",
            json={
                "specversion": specversion,
                "id": id,
                "source": source,
                "type": type,
                "additionalProperties": additional_properties,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[GetApiV2NamespacesNamespaceEventsHistoryResponse]:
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
        HttpResponse[GetApiV2NamespacesNamespaceEventsHistoryResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v2/namespaces/{encode_path_param(namespace)}/events/history",
            method="GET",
            params={
                "before": before,
                "createdBefore": created_before,
                "createdAfter": created_after,
                "receivedBefore": received_before,
                "receivedAfter": received_after,
                "eventContains": event_contains,
                "typeContains": type_contains,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetApiV2NamespacesNamespaceEventsHistoryResponse,
                    parse_obj_as(
                        type_=GetApiV2NamespacesNamespaceEventsHistoryResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def replay_a_event_from_the_event_history(
        self, namespace: str, event_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v2/namespaces/{encode_path_param(namespace)}/events/history/replay/{encode_path_param(event_id)}",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    @contextlib.contextmanager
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
    ) -> typing.Iterator[HttpResponse[typing.Iterator[typing.Any]]]:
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
        typing.Iterator[HttpResponse[typing.Iterator[typing.Any]]]
            OK
        """
        with self._client_wrapper.httpx_client.stream(
            f"api/v2/namespaces/{encode_path_param(namespace)}/events/subscribe",
            method="GET",
            params={
                "createdBefore": created_before,
                "createdAfter": created_after,
                "receivedBefore": received_before,
                "receivedAfter": received_after,
                "eventContains": event_contains,
                "typeContains": type_contains,
            },
            headers={
                "Last-Event-ID": str(last_event_id) if last_event_id is not None else None,
            },
            request_options=request_options,
        ) as _response:

            def _stream() -> HttpResponse[typing.Iterator[typing.Any]]:
                try:
                    if 200 <= _response.status_code < 300:

                        def _iter():
                            _event_source = EventSource(_response)
                            for _sse in _event_source.iter_sse():
                                if _sse.data == None:
                                    return
                                if len(_sse.data) == 0:
                                    continue
                                try:
                                    yield typing.cast(
                                        typing.Any,
                                        parse_sse_obj(
                                            sse=_sse,
                                            type_=typing.Any,
                                        ),
                                    )
                                except JSONDecodeError as e:
                                    warning(f"Skipping SSE event with invalid JSON: {e}, sse: {_sse!r}")
                                except (TypeError, ValueError, KeyError, AttributeError) as e:
                                    warning(
                                        f"Skipping SSE event due to model construction error: {type(e).__name__}: {e}, sse: {_sse!r}"
                                    )
                                except Exception as e:
                                    error(
                                        f"Unexpected error processing SSE event: {type(e).__name__}: {e}, sse: {_sse!r}"
                                    )
                            return

                        return HttpResponse(response=_response, data=_iter())
                    _response.read()
                    _response_json = _response.json()
                except JSONDecodeError:
                    raise ApiError(
                        status_code=_response.status_code, headers=dict(_response.headers), body=_response.text
                    )
                except ValidationError as e:
                    raise ParsingError(
                        status_code=_response.status_code,
                        headers=dict(_response.headers),
                        body=_response.json(),
                        cause=e,
                    )
                raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

            yield _stream()

    def retrieve_a_list_of_event_listeners_within_a_specific_namespace(
        self, namespace: str, *, limit: int, offset: int, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetApiV2NamespacesNamespaceEventsListenersResponse]:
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
        HttpResponse[GetApiV2NamespacesNamespaceEventsListenersResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v2/namespaces/{encode_path_param(namespace)}/events/listeners",
            method="GET",
            params={
                "limit": limit,
                "offset": offset,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetApiV2NamespacesNamespaceEventsListenersResponse,
                    parse_obj_as(
                        type_=GetApiV2NamespacesNamespaceEventsListenersResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def retrieve_details_of_an_individual_event_listener_within_a_namespace(
        self, namespace: str, listener_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetApiV2NamespacesNamespaceEventsListenersListenerIdResponse]:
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
        HttpResponse[GetApiV2NamespacesNamespaceEventsListenersListenerIdResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v2/namespaces/{encode_path_param(namespace)}/events/listeners/{encode_path_param(listener_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetApiV2NamespacesNamespaceEventsListenersListenerIdResponse,
                    parse_obj_as(
                        type_=GetApiV2NamespacesNamespaceEventsListenersListenerIdResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawEventsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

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
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v2/namespaces/{encode_path_param(namespace)}/events/broadcast",
            method="POST",
            json={
                "specversion": specversion,
                "id": id,
                "source": source,
                "type": type,
                "additionalProperties": additional_properties,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[GetApiV2NamespacesNamespaceEventsHistoryResponse]:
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
        AsyncHttpResponse[GetApiV2NamespacesNamespaceEventsHistoryResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v2/namespaces/{encode_path_param(namespace)}/events/history",
            method="GET",
            params={
                "before": before,
                "createdBefore": created_before,
                "createdAfter": created_after,
                "receivedBefore": received_before,
                "receivedAfter": received_after,
                "eventContains": event_contains,
                "typeContains": type_contains,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetApiV2NamespacesNamespaceEventsHistoryResponse,
                    parse_obj_as(
                        type_=GetApiV2NamespacesNamespaceEventsHistoryResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def replay_a_event_from_the_event_history(
        self, namespace: str, event_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v2/namespaces/{encode_path_param(namespace)}/events/history/replay/{encode_path_param(event_id)}",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    @contextlib.asynccontextmanager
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
    ) -> typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[typing.Any]]]:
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
        typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[typing.Any]]]
            OK
        """
        async with self._client_wrapper.httpx_client.stream(
            f"api/v2/namespaces/{encode_path_param(namespace)}/events/subscribe",
            method="GET",
            params={
                "createdBefore": created_before,
                "createdAfter": created_after,
                "receivedBefore": received_before,
                "receivedAfter": received_after,
                "eventContains": event_contains,
                "typeContains": type_contains,
            },
            headers={
                "Last-Event-ID": str(last_event_id) if last_event_id is not None else None,
            },
            request_options=request_options,
        ) as _response:

            async def _stream() -> AsyncHttpResponse[typing.AsyncIterator[typing.Any]]:
                try:
                    if 200 <= _response.status_code < 300:

                        async def _iter():
                            _event_source = EventSource(_response)
                            async for _sse in _event_source.aiter_sse():
                                if _sse.data == None:
                                    return
                                if len(_sse.data) == 0:
                                    continue
                                try:
                                    yield typing.cast(
                                        typing.Any,
                                        parse_sse_obj(
                                            sse=_sse,
                                            type_=typing.Any,
                                        ),
                                    )
                                except JSONDecodeError as e:
                                    warning(f"Skipping SSE event with invalid JSON: {e}, sse: {_sse!r}")
                                except (TypeError, ValueError, KeyError, AttributeError) as e:
                                    warning(
                                        f"Skipping SSE event due to model construction error: {type(e).__name__}: {e}, sse: {_sse!r}"
                                    )
                                except Exception as e:
                                    error(
                                        f"Unexpected error processing SSE event: {type(e).__name__}: {e}, sse: {_sse!r}"
                                    )
                            return

                        return AsyncHttpResponse(response=_response, data=_iter())
                    await _response.aread()
                    _response_json = _response.json()
                except JSONDecodeError:
                    raise ApiError(
                        status_code=_response.status_code, headers=dict(_response.headers), body=_response.text
                    )
                except ValidationError as e:
                    raise ParsingError(
                        status_code=_response.status_code,
                        headers=dict(_response.headers),
                        body=_response.json(),
                        cause=e,
                    )
                raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

            yield await _stream()

    async def retrieve_a_list_of_event_listeners_within_a_specific_namespace(
        self, namespace: str, *, limit: int, offset: int, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetApiV2NamespacesNamespaceEventsListenersResponse]:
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
        AsyncHttpResponse[GetApiV2NamespacesNamespaceEventsListenersResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v2/namespaces/{encode_path_param(namespace)}/events/listeners",
            method="GET",
            params={
                "limit": limit,
                "offset": offset,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetApiV2NamespacesNamespaceEventsListenersResponse,
                    parse_obj_as(
                        type_=GetApiV2NamespacesNamespaceEventsListenersResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def retrieve_details_of_an_individual_event_listener_within_a_namespace(
        self, namespace: str, listener_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetApiV2NamespacesNamespaceEventsListenersListenerIdResponse]:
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
        AsyncHttpResponse[GetApiV2NamespacesNamespaceEventsListenersListenerIdResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v2/namespaces/{encode_path_param(namespace)}/events/listeners/{encode_path_param(listener_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetApiV2NamespacesNamespaceEventsListenersListenerIdResponse,
                    parse_obj_as(
                        type_=GetApiV2NamespacesNamespaceEventsListenersListenerIdResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
