

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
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
from .raw_client import AsyncRawSubscriptionsClient, RawSubscriptionsClient
from .types.get_events_for_subscription_by_id_response import GetEventsForSubscriptionByIdResponse
from .types.get_subscriptions_response import GetSubscriptionsResponse


OMIT = typing.cast(typing.Any, ...)


class SubscriptionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSubscriptionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSubscriptionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSubscriptionsClient
        """
        return self._raw_client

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
    ) -> GetSubscriptionsResponse:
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
        GetSubscriptionsResponse
            A JSON object containing a list of subscriptions

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.subscriptions.get_subscriptions(
            after_id="56a88364e783152127d15340",
            before_id="56a88364e783152127d15340",
            from_id="56a88364e783152127d15340",
            populate="location,item",
            select="type,location.label",
            sort="-move_count,technology",
            until_id="56a88364e783152127d15340",
            id="5b7d6cbd7503c445552a1664",
        )
        """
        _response = self._raw_client.get_subscriptions(
            after=after,
            after_id=after_id,
            before=before,
            before_id=before_id,
            from_=from_,
            from_id=from_id,
            id_only=id_only,
            limit=limit,
            populate=populate,
            results_only=results_only,
            select=select,
            sort=sort,
            until=until,
            until_id=until_id,
            timeout_s=timeout_s,
            id=id,
            time_created=time_created,
            time_updated=time_updated,
            topic_filter=topic_filter,
            description=description,
            database_hold_time_h=database_hold_time_h,
            populate_events=populate_events,
            verify_target_certificate=verify_target_certificate,
            request_options=request_options,
        )
        return _response.data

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
    ) -> ResponseDefaultResource:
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
        ResponseDefaultResource
            A JSON object containing the newly added resource

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.subscriptions.add_subscription()
        """
        _response = self._raw_client.add_subscription(
            custom=custom,
            database_hold_time_h=database_hold_time_h,
            description=description,
            events_url=events_url,
            id=id,
            populate_events=populate_events,
            target_delivery_last_failure=target_delivery_last_failure,
            target_delivery_status=target_delivery_status,
            target_retry=target_retry,
            target_url=target_url,
            time_created=time_created,
            time_updated=time_updated,
            topic_filter=topic_filter,
            url=url,
            verify_target_certificate=verify_target_certificate,
            request_options=request_options,
        )
        return _response.data

    def get_subscription_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Subscription:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Subscription
            A JSON object containing the subscription

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.subscriptions.get_subscription_by_id(
            id="5b8d0b717503c445552a1865",
        )
        """
        _response = self._raw_client.get_subscription_by_id(id, request_options=request_options)
        return _response.data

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
    ) -> ResponseDefaultResource:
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
        ResponseDefaultResource
            A JSON object containing the modified resource

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.subscriptions.update_subscription(
            id_="5b8d0b717503c445552a1865",
        )
        """
        _response = self._raw_client.update_subscription(
            id_,
            custom=custom,
            database_hold_time_h=database_hold_time_h,
            description=description,
            events_url=events_url,
            id=id,
            populate_events=populate_events,
            target_delivery_last_failure=target_delivery_last_failure,
            target_delivery_status=target_delivery_status,
            target_retry=target_retry,
            target_url=target_url,
            time_created=time_created,
            time_updated=time_updated,
            topic_filter=topic_filter,
            url=url,
            verify_target_certificate=verify_target_certificate,
            request_options=request_options,
        )
        return _response.data

    def delete_subscription(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResponseDefaultResource:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseDefaultResource
            A JSON object containing the deleted resource

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.subscriptions.delete_subscription(
            id="5b8d0b717503c445552a1865",
        )
        """
        _response = self._raw_client.delete_subscription(id, request_options=request_options)
        return _response.data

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
    ) -> GetEventsForSubscriptionByIdResponse:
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
        GetEventsForSubscriptionByIdResponse
            A JSON object containing the events for a specific subscription

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.subscriptions.get_events_for_subscription_by_id(
            id_path_param="5b8d0b717503c445552a1865",
            after_id="56a88364e783152127d15340",
            before_id="56a88364e783152127d15340",
            from_id="56a88364e783152127d15340",
            populate="location,item",
            select="type,location.label",
            sort="-move_count,technology",
            until_id="56a88364e783152127d15340",
            id="5b7d6cbd7503c445552a1664",
            topic_resource="5b7d6cbd7503c445552a1664",
        )
        """
        _response = self._raw_client.get_events_for_subscription_by_id(
            id_path_param,
            after=after,
            after_id=after_id,
            before=before,
            before_id=before_id,
            from_=from_,
            from_id=from_id,
            id_only=id_only,
            limit=limit,
            populate=populate,
            results_only=results_only,
            select=select,
            sort=sort,
            until=until,
            until_id=until_id,
            timeout_s=timeout_s,
            id=id,
            time_created=time_created,
            topic_resource_type=topic_resource_type,
            topic_action=topic_action,
            topic_resource=topic_resource,
            time_event=time_event,
            time_expire=time_expire,
            request_options=request_options,
        )
        return _response.data


class AsyncSubscriptionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSubscriptionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSubscriptionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSubscriptionsClient
        """
        return self._raw_client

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
    ) -> GetSubscriptionsResponse:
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
        GetSubscriptionsResponse
            A JSON object containing a list of subscriptions

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.subscriptions.get_subscriptions(
                after_id="56a88364e783152127d15340",
                before_id="56a88364e783152127d15340",
                from_id="56a88364e783152127d15340",
                populate="location,item",
                select="type,location.label",
                sort="-move_count,technology",
                until_id="56a88364e783152127d15340",
                id="5b7d6cbd7503c445552a1664",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_subscriptions(
            after=after,
            after_id=after_id,
            before=before,
            before_id=before_id,
            from_=from_,
            from_id=from_id,
            id_only=id_only,
            limit=limit,
            populate=populate,
            results_only=results_only,
            select=select,
            sort=sort,
            until=until,
            until_id=until_id,
            timeout_s=timeout_s,
            id=id,
            time_created=time_created,
            time_updated=time_updated,
            topic_filter=topic_filter,
            description=description,
            database_hold_time_h=database_hold_time_h,
            populate_events=populate_events,
            verify_target_certificate=verify_target_certificate,
            request_options=request_options,
        )
        return _response.data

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
    ) -> ResponseDefaultResource:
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
        ResponseDefaultResource
            A JSON object containing the newly added resource

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.subscriptions.add_subscription()


        asyncio.run(main())
        """
        _response = await self._raw_client.add_subscription(
            custom=custom,
            database_hold_time_h=database_hold_time_h,
            description=description,
            events_url=events_url,
            id=id,
            populate_events=populate_events,
            target_delivery_last_failure=target_delivery_last_failure,
            target_delivery_status=target_delivery_status,
            target_retry=target_retry,
            target_url=target_url,
            time_created=time_created,
            time_updated=time_updated,
            topic_filter=topic_filter,
            url=url,
            verify_target_certificate=verify_target_certificate,
            request_options=request_options,
        )
        return _response.data

    async def get_subscription_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Subscription:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Subscription
            A JSON object containing the subscription

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.subscriptions.get_subscription_by_id(
                id="5b8d0b717503c445552a1865",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_subscription_by_id(id, request_options=request_options)
        return _response.data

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
    ) -> ResponseDefaultResource:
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
        ResponseDefaultResource
            A JSON object containing the modified resource

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.subscriptions.update_subscription(
                id_="5b8d0b717503c445552a1865",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_subscription(
            id_,
            custom=custom,
            database_hold_time_h=database_hold_time_h,
            description=description,
            events_url=events_url,
            id=id,
            populate_events=populate_events,
            target_delivery_last_failure=target_delivery_last_failure,
            target_delivery_status=target_delivery_status,
            target_retry=target_retry,
            target_url=target_url,
            time_created=time_created,
            time_updated=time_updated,
            topic_filter=topic_filter,
            url=url,
            verify_target_certificate=verify_target_certificate,
            request_options=request_options,
        )
        return _response.data

    async def delete_subscription(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResponseDefaultResource:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseDefaultResource
            A JSON object containing the deleted resource

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.subscriptions.delete_subscription(
                id="5b8d0b717503c445552a1865",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_subscription(id, request_options=request_options)
        return _response.data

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
    ) -> GetEventsForSubscriptionByIdResponse:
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
        GetEventsForSubscriptionByIdResponse
            A JSON object containing the events for a specific subscription

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.subscriptions.get_events_for_subscription_by_id(
                id_path_param="5b8d0b717503c445552a1865",
                after_id="56a88364e783152127d15340",
                before_id="56a88364e783152127d15340",
                from_id="56a88364e783152127d15340",
                populate="location,item",
                select="type,location.label",
                sort="-move_count,technology",
                until_id="56a88364e783152127d15340",
                id="5b7d6cbd7503c445552a1664",
                topic_resource="5b7d6cbd7503c445552a1664",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_events_for_subscription_by_id(
            id_path_param,
            after=after,
            after_id=after_id,
            before=before,
            before_id=before_id,
            from_=from_,
            from_id=from_id,
            id_only=id_only,
            limit=limit,
            populate=populate,
            results_only=results_only,
            select=select,
            sort=sort,
            until=until,
            until_id=until_id,
            timeout_s=timeout_s,
            id=id,
            time_created=time_created,
            topic_resource_type=topic_resource_type,
            topic_action=topic_action,
            topic_resource=topic_resource,
            time_event=time_event,
            time_expire=time_expire,
            request_options=request_options,
        )
        return _response.data
