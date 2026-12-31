

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.event import Event
from ..types.event_topic_action import EventTopicAction
from ..types.event_topic_resource_type import EventTopicResourceType
from ..types.id_read_only import IdReadOnly
from ..types.time_created import TimeCreated
from ..types.time_expire import TimeExpire
from .raw_client import AsyncRawEventsClient, RawEventsClient
from .types.get_events_response import GetEventsResponse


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
    ) -> GetEventsResponse:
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
        GetEventsResponse
            A JSON object containing a list of events

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.events.get_events(
            after_id="56a88364e783152127d15340",
            before_id="56a88364e783152127d15340",
            from_id="56a88364e783152127d15340",
            populate="location,item",
            sort="-move_count,technology",
            until_id="56a88364e783152127d15340",
            id="5b7d6cbd7503c445552a1664",
            topic_resource="5b7d6cbd7503c445552a1664",
        )
        """
        _response = self._raw_client.get_events(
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

    def get_event_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Event:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Event
            A JSON object containing the event

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.events.get_event_by_id(
            id="5b8d0b717503c445552a1865",
        )
        """
        _response = self._raw_client.get_event_by_id(id, request_options=request_options)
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
    ) -> GetEventsResponse:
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
        GetEventsResponse
            A JSON object containing a list of events

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.events.get_events(
                after_id="56a88364e783152127d15340",
                before_id="56a88364e783152127d15340",
                from_id="56a88364e783152127d15340",
                populate="location,item",
                sort="-move_count,technology",
                until_id="56a88364e783152127d15340",
                id="5b7d6cbd7503c445552a1664",
                topic_resource="5b7d6cbd7503c445552a1664",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_events(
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

    async def get_event_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Event:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Event
            A JSON object containing the event

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.events.get_event_by_id(
                id="5b8d0b717503c445552a1865",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_event_by_id(id, request_options=request_options)
        return _response.data
