

import datetime as dt
import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.datetime_utils import serialize_datetime
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.event import Event
from ..types.event_topic_action import EventTopicAction
from ..types.event_topic_resource_type import EventTopicResourceType
from ..types.id_read_only import IdReadOnly
from ..types.time_created import TimeCreated
from ..types.time_expire import TimeExpire
from .types.get_events_response import GetEventsResponse
from pydantic import ValidationError


class RawEventsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_events(
        self,
        *,
        after: typing.Optional[dt.datetime] = None,
        after_id: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        before_id: typing.Optional[str] = None,
        from_: typing.Optional[str] = None,
        from_id: typing.Optional[str] = None,
        id_only: typing.Optional[bool] = None,
        limit: typing.Optional[int] = None,
        populate: typing.Optional[str] = None,
        results_only: typing.Optional[bool] = None,
        sort: typing.Optional[str] = None,
        until: typing.Optional[str] = None,
        until_id: typing.Optional[str] = None,
        timeout_s: typing.Optional[float] = None,
        id: typing.Optional[IdReadOnly] = None,
        time_created: typing.Optional[TimeCreated] = None,
        topic_resource_type: typing.Optional[EventTopicResourceType] = None,
        topic_action: typing.Optional[EventTopicAction] = None,
        topic_resource: typing.Optional[IdReadOnly] = None,
        time_event: typing.Optional[TimeExpire] = None,
        time_expire: typing.Optional[TimeExpire] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetEventsResponse]:
        """
        Parameters
        ----------
        after : typing.Optional[dt.datetime]
            Limits on `time_created`, Marks the start of a range, optionally use `before` to set the end. Result output excludes the given timestamp.

        after_id : typing.Optional[str]
            Limits directly on `id`. Marks the start of a range, optionally use `before_id` to set the end. Result output excludes the given `id` value. Please note that `id` is in chronological order.

        before : typing.Optional[str]
            Limits on `time_created`. Marks the end of a range, optionally use `after` to set the start. Result output excludes the given timestamp.

        before_id : typing.Optional[str]
            Limits directly on `id`. Marks the end of a range, optionally use `after_id` to set the start. Result output excludes the given `id` value. Please note that `id` is in chronological order.

        from_ : typing.Optional[str]
            Limits on `time_created`. Marks the start of a range, optionally use `until` to set the end. Result output includes the given timestamp.

        from_id : typing.Optional[str]
            Limits on `id`. Marks the start of a range, optionally use `until_id` to set the end. Result output includes the given `id` value. Please note that `id` is in chronological order.

        id_only : typing.Optional[bool]
            Removes `url` fields from output and shows `_id` instead of `_url` in references.

        limit : typing.Optional[int]
            Sets the maximum number of returned resources. You may increase this number to large values, keep in mind that query times could become large. We advise you to use the pagination feature whenever you can.

        populate : typing.Optional[str]
            Expand a reference into the actual resource (lookup). You may add multiple fields by giving a comma separated value.

        results_only : typing.Optional[bool]
            Removes response envelope with information about query, only sends back a JSON array with the applicable resources.

        sort : typing.Optional[str]
            Allows you to sort on on or more fields in the resource. You may append a minus sign (`-`) to request reverse order (new to old).

        until : typing.Optional[str]
            Limits on `time_created`. Marks the end of a range, optionally use `from` to set the start. Result output includes the given timestamp.

        until_id : typing.Optional[str]
            Limits on `id`. Marks the end of a range, optionally use `from_id` to set the start. Result output includes the given `id` value. Please note that `id` is in chronological order.

        timeout_s : typing.Optional[float]
            Overrides the default query timeout (in seconds). A value of 0 means unlimited. IMPORTANT: using high timeouts in production code is strongly discouraged as it may lead to stability issues.

        id : typing.Optional[IdReadOnly]
            Unique identifier

        time_created : typing.Optional[TimeCreated]
            Filter on the time the resource was created.

        topic_resource_type : typing.Optional[EventTopicResourceType]
            Filter on the topic resource type

        topic_action : typing.Optional[EventTopicAction]
            Filter on the topic action

        topic_resource : typing.Optional[IdReadOnly]
            Filter on the topic resource id

        time_event : typing.Optional[TimeExpire]
            Filter on the time the event was generated on the device.

        time_expire : typing.Optional[TimeExpire]
            Filter on the time the event will expire.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetEventsResponse]
            A JSON object containing a list of events
        """
        _response = self._client_wrapper.httpx_client.request(
            "events",
            method="GET",
            params={
                "after": serialize_datetime(after) if after is not None else None,
                "after_id": after_id,
                "before": before,
                "before_id": before_id,
                "from": from_,
                "from_id": from_id,
                "id_only": id_only,
                "limit": limit,
                "populate": populate,
                "results_only": results_only,
                "sort": sort,
                "until": until,
                "until_id": until_id,
                "timeout_s": timeout_s,
                "id": id,
                "time_created": time_created,
                "topic.resource_type": topic_resource_type,
                "topic.action": topic_action,
                "topic.resource": topic_resource,
                "time_event": time_event,
                "time_expire": time_expire,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetEventsResponse,
                    parse_obj_as(
                        type_=GetEventsResponse,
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

    def get_event_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Event]:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Event]
            A JSON object containing the event
        """
        _response = self._client_wrapper.httpx_client.request(
            f"events/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Event,
                    parse_obj_as(
                        type_=Event,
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

    async def get_events(
        self,
        *,
        after: typing.Optional[dt.datetime] = None,
        after_id: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        before_id: typing.Optional[str] = None,
        from_: typing.Optional[str] = None,
        from_id: typing.Optional[str] = None,
        id_only: typing.Optional[bool] = None,
        limit: typing.Optional[int] = None,
        populate: typing.Optional[str] = None,
        results_only: typing.Optional[bool] = None,
        sort: typing.Optional[str] = None,
        until: typing.Optional[str] = None,
        until_id: typing.Optional[str] = None,
        timeout_s: typing.Optional[float] = None,
        id: typing.Optional[IdReadOnly] = None,
        time_created: typing.Optional[TimeCreated] = None,
        topic_resource_type: typing.Optional[EventTopicResourceType] = None,
        topic_action: typing.Optional[EventTopicAction] = None,
        topic_resource: typing.Optional[IdReadOnly] = None,
        time_event: typing.Optional[TimeExpire] = None,
        time_expire: typing.Optional[TimeExpire] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetEventsResponse]:
        """
        Parameters
        ----------
        after : typing.Optional[dt.datetime]
            Limits on `time_created`, Marks the start of a range, optionally use `before` to set the end. Result output excludes the given timestamp.

        after_id : typing.Optional[str]
            Limits directly on `id`. Marks the start of a range, optionally use `before_id` to set the end. Result output excludes the given `id` value. Please note that `id` is in chronological order.

        before : typing.Optional[str]
            Limits on `time_created`. Marks the end of a range, optionally use `after` to set the start. Result output excludes the given timestamp.

        before_id : typing.Optional[str]
            Limits directly on `id`. Marks the end of a range, optionally use `after_id` to set the start. Result output excludes the given `id` value. Please note that `id` is in chronological order.

        from_ : typing.Optional[str]
            Limits on `time_created`. Marks the start of a range, optionally use `until` to set the end. Result output includes the given timestamp.

        from_id : typing.Optional[str]
            Limits on `id`. Marks the start of a range, optionally use `until_id` to set the end. Result output includes the given `id` value. Please note that `id` is in chronological order.

        id_only : typing.Optional[bool]
            Removes `url` fields from output and shows `_id` instead of `_url` in references.

        limit : typing.Optional[int]
            Sets the maximum number of returned resources. You may increase this number to large values, keep in mind that query times could become large. We advise you to use the pagination feature whenever you can.

        populate : typing.Optional[str]
            Expand a reference into the actual resource (lookup). You may add multiple fields by giving a comma separated value.

        results_only : typing.Optional[bool]
            Removes response envelope with information about query, only sends back a JSON array with the applicable resources.

        sort : typing.Optional[str]
            Allows you to sort on on or more fields in the resource. You may append a minus sign (`-`) to request reverse order (new to old).

        until : typing.Optional[str]
            Limits on `time_created`. Marks the end of a range, optionally use `from` to set the start. Result output includes the given timestamp.

        until_id : typing.Optional[str]
            Limits on `id`. Marks the end of a range, optionally use `from_id` to set the start. Result output includes the given `id` value. Please note that `id` is in chronological order.

        timeout_s : typing.Optional[float]
            Overrides the default query timeout (in seconds). A value of 0 means unlimited. IMPORTANT: using high timeouts in production code is strongly discouraged as it may lead to stability issues.

        id : typing.Optional[IdReadOnly]
            Unique identifier

        time_created : typing.Optional[TimeCreated]
            Filter on the time the resource was created.

        topic_resource_type : typing.Optional[EventTopicResourceType]
            Filter on the topic resource type

        topic_action : typing.Optional[EventTopicAction]
            Filter on the topic action

        topic_resource : typing.Optional[IdReadOnly]
            Filter on the topic resource id

        time_event : typing.Optional[TimeExpire]
            Filter on the time the event was generated on the device.

        time_expire : typing.Optional[TimeExpire]
            Filter on the time the event will expire.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetEventsResponse]
            A JSON object containing a list of events
        """
        _response = await self._client_wrapper.httpx_client.request(
            "events",
            method="GET",
            params={
                "after": serialize_datetime(after) if after is not None else None,
                "after_id": after_id,
                "before": before,
                "before_id": before_id,
                "from": from_,
                "from_id": from_id,
                "id_only": id_only,
                "limit": limit,
                "populate": populate,
                "results_only": results_only,
                "sort": sort,
                "until": until,
                "until_id": until_id,
                "timeout_s": timeout_s,
                "id": id,
                "time_created": time_created,
                "topic.resource_type": topic_resource_type,
                "topic.action": topic_action,
                "topic.resource": topic_resource,
                "time_event": time_event,
                "time_expire": time_expire,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetEventsResponse,
                    parse_obj_as(
                        type_=GetEventsResponse,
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

    async def get_event_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Event]:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Event]
            A JSON object containing the event
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"events/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Event,
                    parse_obj_as(
                        type_=Event,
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
