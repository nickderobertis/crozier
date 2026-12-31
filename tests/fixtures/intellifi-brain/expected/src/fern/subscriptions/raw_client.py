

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
from ..types.custom import Custom
from ..types.event_topic_action import EventTopicAction
from ..types.event_topic_resource_type import EventTopicResourceType
from ..types.id_read_only import IdReadOnly
from ..types.response_default_resource import ResponseDefaultResource
from ..types.subscription import Subscription
from ..types.time_created import TimeCreated
from ..types.time_expire import TimeExpire
from ..types.time_updated import TimeUpdated
from ..types.url import Url
from .types.get_events_for_subscription_by_id_response import GetEventsForSubscriptionByIdResponse
from .types.get_subscriptions_response import GetSubscriptionsResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawSubscriptionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_subscriptions(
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
        select: typing.Optional[str] = None,
        sort: typing.Optional[str] = None,
        until: typing.Optional[str] = None,
        until_id: typing.Optional[str] = None,
        timeout_s: typing.Optional[float] = None,
        id: typing.Optional[IdReadOnly] = None,
        time_created: typing.Optional[TimeCreated] = None,
        time_updated: typing.Optional[TimeUpdated] = None,
        topic_filter: typing.Optional[str] = None,
        description: typing.Optional[str] = None,
        database_hold_time_h: typing.Optional[int] = None,
        populate_events: typing.Optional[bool] = None,
        verify_target_certificate: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetSubscriptionsResponse]:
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

        select : typing.Optional[str]
            Select which properties should be returned. You may add multiple fields by giving a comma separated value. Select can also be used together with populate: Specify the resource first, then a period(.) followed by the field.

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

        time_updated : typing.Optional[TimeUpdated]
            Filter on the time the resource was last updated

        topic_filter : typing.Optional[str]
            Filter on the topic filter. Make sure to use [percent-encoding](https://en.wikipedia.org/wiki/Percent-encoding) in the query parameter.

        description : typing.Optional[str]
            Filter based on the description.

        database_hold_time_h : typing.Optional[int]
            Filter based on the number of hours events are retained in the database.

        populate_events : typing.Optional[bool]
            Filter based on subscriptions that populate the events

        verify_target_certificate : typing.Optional[bool]
            Filter on the verification of the target certificate.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetSubscriptionsResponse]
            A JSON object containing a list of subscriptions
        """
        _response = self._client_wrapper.httpx_client.request(
            "subscriptions",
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
                "select": select,
                "sort": sort,
                "until": until,
                "until_id": until_id,
                "timeout_s": timeout_s,
                "id": id,
                "time_created": time_created,
                "time_updated": time_updated,
                "topic_filter": topic_filter,
                "description": description,
                "database_hold_time_h": database_hold_time_h,
                "populate_events": populate_events,
                "verify_target_certificate": verify_target_certificate,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetSubscriptionsResponse,
                    parse_obj_as(
                        type_=GetSubscriptionsResponse,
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

    def add_subscription(
        self,
        *,
        custom: typing.Optional[Custom] = OMIT,
        database_hold_time_h: typing.Optional[int] = OMIT,
        description: typing.Optional[str] = OMIT,
        events_url: typing.Optional[Url] = OMIT,
        id: typing.Optional[IdReadOnly] = OMIT,
        populate_events: typing.Optional[bool] = OMIT,
        target_delivery_last_failure: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        target_delivery_status: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        target_retry: typing.Optional[bool] = OMIT,
        target_url: typing.Optional[str] = OMIT,
        time_created: typing.Optional[TimeCreated] = OMIT,
        time_updated: typing.Optional[TimeUpdated] = OMIT,
        topic_filter: typing.Optional[str] = OMIT,
        url: typing.Optional[Url] = OMIT,
        verify_target_certificate: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ResponseDefaultResource]:
        """
        Parameters
        ----------
        custom : typing.Optional[Custom]

        database_hold_time_h : typing.Optional[int]
            The number of hours this event is retained in the database. *Only use larger numbers if you know what you are doing.* A couple of hours is enough for most use cases.

        description : typing.Optional[str]
            Additional field to add some notes about this subscription.

        events_url : typing.Optional[Url]

        id : typing.Optional[IdReadOnly]

        populate_events : typing.Optional[bool]
            If set to `true`, resource references in an event (e.g. the location an item moved to) are resolved and populated with data instead of giving just an ID.

        target_delivery_last_failure : typing.Optional[typing.Dict[str, typing.Any]]
            If `target_url` is set or has been set before, and delivery to the target URL failed at least once, this contains debugging information about the nature of the most recent failure.

        target_delivery_status : typing.Optional[typing.Dict[str, typing.Any]]
            If `target_url` is set, `target_delivery_status.ok` will be `true` or `false` depending on whether events are being succesfully delivered. `target_delivery_status.since` indicates when t his status last changed.

        target_retry : typing.Optional[bool]
            Set to `true` if you want our server to retry if `target_url` is not giving back a `2xx` success code.

        target_url : typing.Optional[str]
            Url to an external service that all applicable events are pushed to (webhook). Configure to `null` if you don't wish to use this (default).

        time_created : typing.Optional[TimeCreated]

        time_updated : typing.Optional[TimeUpdated]

        topic_filter : typing.Optional[str]
            MQTT filter that is applied to all events. Allows you to select and filter events. See [Event filtering](https://intellifi.zendesk.com/hc/en-us/articles/360008791494) for more information

        url : typing.Optional[Url]

        verify_target_certificate : typing.Optional[bool]
            Whether or not the `target_url` endpoint TLS certificate is verified to be valid.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ResponseDefaultResource]
            A JSON object containing the newly added resource
        """
        _response = self._client_wrapper.httpx_client.request(
            "subscriptions",
            method="POST",
            json={
                "custom": custom,
                "database_hold_time_h": database_hold_time_h,
                "description": description,
                "events_url": events_url,
                "id": id,
                "populate_events": populate_events,
                "target_delivery_last_failure": target_delivery_last_failure,
                "target_delivery_status": target_delivery_status,
                "target_retry": target_retry,
                "target_url": target_url,
                "time_created": time_created,
                "time_updated": time_updated,
                "topic_filter": topic_filter,
                "url": url,
                "verify_target_certificate": verify_target_certificate,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ResponseDefaultResource,
                    parse_obj_as(
                        type_=ResponseDefaultResource,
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

    def get_subscription_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Subscription]:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Subscription]
            A JSON object containing the subscription
        """
        _response = self._client_wrapper.httpx_client.request(
            f"subscriptions/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Subscription,
                    parse_obj_as(
                        type_=Subscription,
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

    def update_subscription(
        self,
        id_: str,
        *,
        custom: typing.Optional[Custom] = OMIT,
        database_hold_time_h: typing.Optional[int] = OMIT,
        description: typing.Optional[str] = OMIT,
        events_url: typing.Optional[Url] = OMIT,
        id: typing.Optional[IdReadOnly] = OMIT,
        populate_events: typing.Optional[bool] = OMIT,
        target_delivery_last_failure: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        target_delivery_status: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        target_retry: typing.Optional[bool] = OMIT,
        target_url: typing.Optional[str] = OMIT,
        time_created: typing.Optional[TimeCreated] = OMIT,
        time_updated: typing.Optional[TimeUpdated] = OMIT,
        topic_filter: typing.Optional[str] = OMIT,
        url: typing.Optional[Url] = OMIT,
        verify_target_certificate: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ResponseDefaultResource]:
        """
        Parameters
        ----------
        id_ : str
            Unique identifier

        custom : typing.Optional[Custom]

        database_hold_time_h : typing.Optional[int]
            The number of hours this event is retained in the database. *Only use larger numbers if you know what you are doing.* A couple of hours is enough for most use cases.

        description : typing.Optional[str]
            Additional field to add some notes about this subscription.

        events_url : typing.Optional[Url]

        id : typing.Optional[IdReadOnly]

        populate_events : typing.Optional[bool]
            If set to `true`, resource references in an event (e.g. the location an item moved to) are resolved and populated with data instead of giving just an ID.

        target_delivery_last_failure : typing.Optional[typing.Dict[str, typing.Any]]
            If `target_url` is set or has been set before, and delivery to the target URL failed at least once, this contains debugging information about the nature of the most recent failure.

        target_delivery_status : typing.Optional[typing.Dict[str, typing.Any]]
            If `target_url` is set, `target_delivery_status.ok` will be `true` or `false` depending on whether events are being succesfully delivered. `target_delivery_status.since` indicates when t his status last changed.

        target_retry : typing.Optional[bool]
            Set to `true` if you want our server to retry if `target_url` is not giving back a `2xx` success code.

        target_url : typing.Optional[str]
            Url to an external service that all applicable events are pushed to (webhook). Configure to `null` if you don't wish to use this (default).

        time_created : typing.Optional[TimeCreated]

        time_updated : typing.Optional[TimeUpdated]

        topic_filter : typing.Optional[str]
            MQTT filter that is applied to all events. Allows you to select and filter events. See [Event filtering](https://intellifi.zendesk.com/hc/en-us/articles/360008791494) for more information

        url : typing.Optional[Url]

        verify_target_certificate : typing.Optional[bool]
            Whether or not the `target_url` endpoint TLS certificate is verified to be valid.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ResponseDefaultResource]
            A JSON object containing the modified resource
        """
        _response = self._client_wrapper.httpx_client.request(
            f"subscriptions/{encode_path_param(id_)}",
            method="PUT",
            json={
                "custom": custom,
                "database_hold_time_h": database_hold_time_h,
                "description": description,
                "events_url": events_url,
                "id": id,
                "populate_events": populate_events,
                "target_delivery_last_failure": target_delivery_last_failure,
                "target_delivery_status": target_delivery_status,
                "target_retry": target_retry,
                "target_url": target_url,
                "time_created": time_created,
                "time_updated": time_updated,
                "topic_filter": topic_filter,
                "url": url,
                "verify_target_certificate": verify_target_certificate,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ResponseDefaultResource,
                    parse_obj_as(
                        type_=ResponseDefaultResource,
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

    def delete_subscription(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ResponseDefaultResource]:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ResponseDefaultResource]
            A JSON object containing the deleted resource
        """
        _response = self._client_wrapper.httpx_client.request(
            f"subscriptions/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ResponseDefaultResource,
                    parse_obj_as(
                        type_=ResponseDefaultResource,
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

    def get_events_for_subscription_by_id(
        self,
        id_path_param: str,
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
        select: typing.Optional[str] = None,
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
    ) -> HttpResponse[GetEventsForSubscriptionByIdResponse]:
        """
        Parameters
        ----------
        id_path_param : str
            Unique identifier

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

        select : typing.Optional[str]
            Select which properties should be returned. You may add multiple fields by giving a comma separated value. Select can also be used together with populate: Specify the resource first, then a period(.) followed by the field.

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
        HttpResponse[GetEventsForSubscriptionByIdResponse]
            A JSON object containing the events for a specific subscription
        """
        _response = self._client_wrapper.httpx_client.request(
            f"subscriptions/{encode_path_param(id_path_param)}/events",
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
                "select": select,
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
                    GetEventsForSubscriptionByIdResponse,
                    parse_obj_as(
                        type_=GetEventsForSubscriptionByIdResponse,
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


class AsyncRawSubscriptionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_subscriptions(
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
        select: typing.Optional[str] = None,
        sort: typing.Optional[str] = None,
        until: typing.Optional[str] = None,
        until_id: typing.Optional[str] = None,
        timeout_s: typing.Optional[float] = None,
        id: typing.Optional[IdReadOnly] = None,
        time_created: typing.Optional[TimeCreated] = None,
        time_updated: typing.Optional[TimeUpdated] = None,
        topic_filter: typing.Optional[str] = None,
        description: typing.Optional[str] = None,
        database_hold_time_h: typing.Optional[int] = None,
        populate_events: typing.Optional[bool] = None,
        verify_target_certificate: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetSubscriptionsResponse]:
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

        select : typing.Optional[str]
            Select which properties should be returned. You may add multiple fields by giving a comma separated value. Select can also be used together with populate: Specify the resource first, then a period(.) followed by the field.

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

        time_updated : typing.Optional[TimeUpdated]
            Filter on the time the resource was last updated

        topic_filter : typing.Optional[str]
            Filter on the topic filter. Make sure to use [percent-encoding](https://en.wikipedia.org/wiki/Percent-encoding) in the query parameter.

        description : typing.Optional[str]
            Filter based on the description.

        database_hold_time_h : typing.Optional[int]
            Filter based on the number of hours events are retained in the database.

        populate_events : typing.Optional[bool]
            Filter based on subscriptions that populate the events

        verify_target_certificate : typing.Optional[bool]
            Filter on the verification of the target certificate.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetSubscriptionsResponse]
            A JSON object containing a list of subscriptions
        """
        _response = await self._client_wrapper.httpx_client.request(
            "subscriptions",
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
                "select": select,
                "sort": sort,
                "until": until,
                "until_id": until_id,
                "timeout_s": timeout_s,
                "id": id,
                "time_created": time_created,
                "time_updated": time_updated,
                "topic_filter": topic_filter,
                "description": description,
                "database_hold_time_h": database_hold_time_h,
                "populate_events": populate_events,
                "verify_target_certificate": verify_target_certificate,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetSubscriptionsResponse,
                    parse_obj_as(
                        type_=GetSubscriptionsResponse,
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

    async def add_subscription(
        self,
        *,
        custom: typing.Optional[Custom] = OMIT,
        database_hold_time_h: typing.Optional[int] = OMIT,
        description: typing.Optional[str] = OMIT,
        events_url: typing.Optional[Url] = OMIT,
        id: typing.Optional[IdReadOnly] = OMIT,
        populate_events: typing.Optional[bool] = OMIT,
        target_delivery_last_failure: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        target_delivery_status: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        target_retry: typing.Optional[bool] = OMIT,
        target_url: typing.Optional[str] = OMIT,
        time_created: typing.Optional[TimeCreated] = OMIT,
        time_updated: typing.Optional[TimeUpdated] = OMIT,
        topic_filter: typing.Optional[str] = OMIT,
        url: typing.Optional[Url] = OMIT,
        verify_target_certificate: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ResponseDefaultResource]:
        """
        Parameters
        ----------
        custom : typing.Optional[Custom]

        database_hold_time_h : typing.Optional[int]
            The number of hours this event is retained in the database. *Only use larger numbers if you know what you are doing.* A couple of hours is enough for most use cases.

        description : typing.Optional[str]
            Additional field to add some notes about this subscription.

        events_url : typing.Optional[Url]

        id : typing.Optional[IdReadOnly]

        populate_events : typing.Optional[bool]
            If set to `true`, resource references in an event (e.g. the location an item moved to) are resolved and populated with data instead of giving just an ID.

        target_delivery_last_failure : typing.Optional[typing.Dict[str, typing.Any]]
            If `target_url` is set or has been set before, and delivery to the target URL failed at least once, this contains debugging information about the nature of the most recent failure.

        target_delivery_status : typing.Optional[typing.Dict[str, typing.Any]]
            If `target_url` is set, `target_delivery_status.ok` will be `true` or `false` depending on whether events are being succesfully delivered. `target_delivery_status.since` indicates when t his status last changed.

        target_retry : typing.Optional[bool]
            Set to `true` if you want our server to retry if `target_url` is not giving back a `2xx` success code.

        target_url : typing.Optional[str]
            Url to an external service that all applicable events are pushed to (webhook). Configure to `null` if you don't wish to use this (default).

        time_created : typing.Optional[TimeCreated]

        time_updated : typing.Optional[TimeUpdated]

        topic_filter : typing.Optional[str]
            MQTT filter that is applied to all events. Allows you to select and filter events. See [Event filtering](https://intellifi.zendesk.com/hc/en-us/articles/360008791494) for more information

        url : typing.Optional[Url]

        verify_target_certificate : typing.Optional[bool]
            Whether or not the `target_url` endpoint TLS certificate is verified to be valid.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ResponseDefaultResource]
            A JSON object containing the newly added resource
        """
        _response = await self._client_wrapper.httpx_client.request(
            "subscriptions",
            method="POST",
            json={
                "custom": custom,
                "database_hold_time_h": database_hold_time_h,
                "description": description,
                "events_url": events_url,
                "id": id,
                "populate_events": populate_events,
                "target_delivery_last_failure": target_delivery_last_failure,
                "target_delivery_status": target_delivery_status,
                "target_retry": target_retry,
                "target_url": target_url,
                "time_created": time_created,
                "time_updated": time_updated,
                "topic_filter": topic_filter,
                "url": url,
                "verify_target_certificate": verify_target_certificate,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ResponseDefaultResource,
                    parse_obj_as(
                        type_=ResponseDefaultResource,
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

    async def get_subscription_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Subscription]:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Subscription]
            A JSON object containing the subscription
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"subscriptions/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Subscription,
                    parse_obj_as(
                        type_=Subscription,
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

    async def update_subscription(
        self,
        id_: str,
        *,
        custom: typing.Optional[Custom] = OMIT,
        database_hold_time_h: typing.Optional[int] = OMIT,
        description: typing.Optional[str] = OMIT,
        events_url: typing.Optional[Url] = OMIT,
        id: typing.Optional[IdReadOnly] = OMIT,
        populate_events: typing.Optional[bool] = OMIT,
        target_delivery_last_failure: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        target_delivery_status: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        target_retry: typing.Optional[bool] = OMIT,
        target_url: typing.Optional[str] = OMIT,
        time_created: typing.Optional[TimeCreated] = OMIT,
        time_updated: typing.Optional[TimeUpdated] = OMIT,
        topic_filter: typing.Optional[str] = OMIT,
        url: typing.Optional[Url] = OMIT,
        verify_target_certificate: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ResponseDefaultResource]:
        """
        Parameters
        ----------
        id_ : str
            Unique identifier

        custom : typing.Optional[Custom]

        database_hold_time_h : typing.Optional[int]
            The number of hours this event is retained in the database. *Only use larger numbers if you know what you are doing.* A couple of hours is enough for most use cases.

        description : typing.Optional[str]
            Additional field to add some notes about this subscription.

        events_url : typing.Optional[Url]

        id : typing.Optional[IdReadOnly]

        populate_events : typing.Optional[bool]
            If set to `true`, resource references in an event (e.g. the location an item moved to) are resolved and populated with data instead of giving just an ID.

        target_delivery_last_failure : typing.Optional[typing.Dict[str, typing.Any]]
            If `target_url` is set or has been set before, and delivery to the target URL failed at least once, this contains debugging information about the nature of the most recent failure.

        target_delivery_status : typing.Optional[typing.Dict[str, typing.Any]]
            If `target_url` is set, `target_delivery_status.ok` will be `true` or `false` depending on whether events are being succesfully delivered. `target_delivery_status.since` indicates when t his status last changed.

        target_retry : typing.Optional[bool]
            Set to `true` if you want our server to retry if `target_url` is not giving back a `2xx` success code.

        target_url : typing.Optional[str]
            Url to an external service that all applicable events are pushed to (webhook). Configure to `null` if you don't wish to use this (default).

        time_created : typing.Optional[TimeCreated]

        time_updated : typing.Optional[TimeUpdated]

        topic_filter : typing.Optional[str]
            MQTT filter that is applied to all events. Allows you to select and filter events. See [Event filtering](https://intellifi.zendesk.com/hc/en-us/articles/360008791494) for more information

        url : typing.Optional[Url]

        verify_target_certificate : typing.Optional[bool]
            Whether or not the `target_url` endpoint TLS certificate is verified to be valid.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ResponseDefaultResource]
            A JSON object containing the modified resource
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"subscriptions/{encode_path_param(id_)}",
            method="PUT",
            json={
                "custom": custom,
                "database_hold_time_h": database_hold_time_h,
                "description": description,
                "events_url": events_url,
                "id": id,
                "populate_events": populate_events,
                "target_delivery_last_failure": target_delivery_last_failure,
                "target_delivery_status": target_delivery_status,
                "target_retry": target_retry,
                "target_url": target_url,
                "time_created": time_created,
                "time_updated": time_updated,
                "topic_filter": topic_filter,
                "url": url,
                "verify_target_certificate": verify_target_certificate,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ResponseDefaultResource,
                    parse_obj_as(
                        type_=ResponseDefaultResource,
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

    async def delete_subscription(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ResponseDefaultResource]:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ResponseDefaultResource]
            A JSON object containing the deleted resource
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"subscriptions/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ResponseDefaultResource,
                    parse_obj_as(
                        type_=ResponseDefaultResource,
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

    async def get_events_for_subscription_by_id(
        self,
        id_path_param: str,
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
        select: typing.Optional[str] = None,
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
    ) -> AsyncHttpResponse[GetEventsForSubscriptionByIdResponse]:
        """
        Parameters
        ----------
        id_path_param : str
            Unique identifier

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

        select : typing.Optional[str]
            Select which properties should be returned. You may add multiple fields by giving a comma separated value. Select can also be used together with populate: Specify the resource first, then a period(.) followed by the field.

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
        AsyncHttpResponse[GetEventsForSubscriptionByIdResponse]
            A JSON object containing the events for a specific subscription
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"subscriptions/{encode_path_param(id_path_param)}/events",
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
                "select": select,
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
                    GetEventsForSubscriptionByIdResponse,
                    parse_obj_as(
                        type_=GetEventsForSubscriptionByIdResponse,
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
