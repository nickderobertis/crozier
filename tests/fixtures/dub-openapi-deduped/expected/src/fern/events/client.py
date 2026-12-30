

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.continent_code import ContinentCode
from ..types.country_code import CountryCode
from ..types.region_code import RegionCode
from .raw_client import AsyncRawEventsClient, RawEventsClient
from .types.list_events_request_event import ListEventsRequestEvent
from .types.list_events_request_interval import ListEventsRequestInterval
from .types.list_events_request_order import ListEventsRequestOrder
from .types.list_events_request_sort_by import ListEventsRequestSortBy
from .types.list_events_request_trigger import ListEventsRequestTrigger
from .types.list_events_response import ListEventsResponse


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
        event: typing.Optional[ListEventsRequestEvent] = None,
        domain: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        link_id: typing.Optional[str] = None,
        external_id: typing.Optional[str] = None,
        interval: typing.Optional[ListEventsRequestInterval] = None,
        start: typing.Optional[str] = None,
        end: typing.Optional[str] = None,
        timezone: typing.Optional[str] = None,
        country: typing.Optional[CountryCode] = None,
        city: typing.Optional[str] = None,
        region: typing.Optional[RegionCode] = None,
        continent: typing.Optional[ContinentCode] = None,
        device: typing.Optional[str] = None,
        browser: typing.Optional[str] = None,
        os: typing.Optional[str] = None,
        trigger: typing.Optional[ListEventsRequestTrigger] = None,
        referer: typing.Optional[str] = None,
        referer_url: typing.Optional[str] = None,
        url: typing.Optional[str] = None,
        tag_id: typing.Optional[str] = None,
        tag_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        qr: typing.Optional[bool] = None,
        root: typing.Optional[bool] = None,
        page: typing.Optional[float] = None,
        limit: typing.Optional[float] = None,
        order: typing.Optional[ListEventsRequestOrder] = None,
        sort_by: typing.Optional[ListEventsRequestSortBy] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListEventsResponse:
        """
        Retrieve a paginated list of events for the authenticated workspace.

        Parameters
        ----------
        event : typing.Optional[ListEventsRequestEvent]
            The type of event to retrieve analytics for. Defaults to 'clicks'.

        domain : typing.Optional[str]
            The domain to filter analytics for.

        key : typing.Optional[str]
            The short link slug.

        link_id : typing.Optional[str]
            The unique ID of the short link on Dub.

        external_id : typing.Optional[str]
            This is the ID of the link in the your database. Must be prefixed with 'ext_' when passed as a query parameter.

        interval : typing.Optional[ListEventsRequestInterval]
            The interval to retrieve events for. Takes precedence over start and end. If undefined, defaults to 24h.

        start : typing.Optional[str]
            The start date and time when to retrieve analytics from. Takes precedence over `interval`.

        end : typing.Optional[str]
            The end date and time when to retrieve analytics from. If not provided, defaults to the current date. Takes precedence over `interval`.

        timezone : typing.Optional[str]
            The IANA time zone code for aligning timeseries granularity (e.g. America/New_York). Defaults to UTC.

        country : typing.Optional[CountryCode]
            The country to retrieve analytics for.

        city : typing.Optional[str]
            The city to retrieve analytics for.

        region : typing.Optional[RegionCode]
            The ISO 3166-2 region code to retrieve analytics for.

        continent : typing.Optional[ContinentCode]
            The continent to retrieve analytics for.

        device : typing.Optional[str]
            The device to retrieve analytics for.

        browser : typing.Optional[str]
            The browser to retrieve analytics for.

        os : typing.Optional[str]
            The OS to retrieve analytics for.

        trigger : typing.Optional[ListEventsRequestTrigger]
            The trigger to retrieve analytics for. If undefined, return both QR and link clicks.

        referer : typing.Optional[str]
            The referer to retrieve analytics for.

        referer_url : typing.Optional[str]
            The full referer URL to retrieve analytics for.

        url : typing.Optional[str]
            The URL to retrieve analytics for.

        tag_id : typing.Optional[str]
            Deprecated. Use `tagIds` instead. The tag ID to retrieve analytics for.

        tag_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            The tag IDs to retrieve analytics for.

        qr : typing.Optional[bool]
            Deprecated. Use the `trigger` field instead. Filter for QR code scans. If true, filter for QR codes only. If false, filter for links only. If undefined, return both.

        root : typing.Optional[bool]
            Filter for root domains. If true, filter for domains only. If false, filter for links only. If undefined, return both.

        page : typing.Optional[float]

        limit : typing.Optional[float]

        order : typing.Optional[ListEventsRequestOrder]

        sort_by : typing.Optional[ListEventsRequestSortBy]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListEventsResponse
            A list of events

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.events.list_events(
            timezone="America/New_York",
            city="New York",
            device="Desktop",
            browser="Chrome",
            os="Windows",
            referer="google.com",
            referer_url="https://dub.co/blog",
        )
        """
        _response = self._raw_client.list_events(
            event=event,
            domain=domain,
            key=key,
            link_id=link_id,
            external_id=external_id,
            interval=interval,
            start=start,
            end=end,
            timezone=timezone,
            country=country,
            city=city,
            region=region,
            continent=continent,
            device=device,
            browser=browser,
            os=os,
            trigger=trigger,
            referer=referer,
            referer_url=referer_url,
            url=url,
            tag_id=tag_id,
            tag_ids=tag_ids,
            qr=qr,
            root=root,
            page=page,
            limit=limit,
            order=order,
            sort_by=sort_by,
            request_options=request_options,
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

    async def list_events(
        self,
        *,
        event: typing.Optional[ListEventsRequestEvent] = None,
        domain: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        link_id: typing.Optional[str] = None,
        external_id: typing.Optional[str] = None,
        interval: typing.Optional[ListEventsRequestInterval] = None,
        start: typing.Optional[str] = None,
        end: typing.Optional[str] = None,
        timezone: typing.Optional[str] = None,
        country: typing.Optional[CountryCode] = None,
        city: typing.Optional[str] = None,
        region: typing.Optional[RegionCode] = None,
        continent: typing.Optional[ContinentCode] = None,
        device: typing.Optional[str] = None,
        browser: typing.Optional[str] = None,
        os: typing.Optional[str] = None,
        trigger: typing.Optional[ListEventsRequestTrigger] = None,
        referer: typing.Optional[str] = None,
        referer_url: typing.Optional[str] = None,
        url: typing.Optional[str] = None,
        tag_id: typing.Optional[str] = None,
        tag_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        qr: typing.Optional[bool] = None,
        root: typing.Optional[bool] = None,
        page: typing.Optional[float] = None,
        limit: typing.Optional[float] = None,
        order: typing.Optional[ListEventsRequestOrder] = None,
        sort_by: typing.Optional[ListEventsRequestSortBy] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListEventsResponse:
        """
        Retrieve a paginated list of events for the authenticated workspace.

        Parameters
        ----------
        event : typing.Optional[ListEventsRequestEvent]
            The type of event to retrieve analytics for. Defaults to 'clicks'.

        domain : typing.Optional[str]
            The domain to filter analytics for.

        key : typing.Optional[str]
            The short link slug.

        link_id : typing.Optional[str]
            The unique ID of the short link on Dub.

        external_id : typing.Optional[str]
            This is the ID of the link in the your database. Must be prefixed with 'ext_' when passed as a query parameter.

        interval : typing.Optional[ListEventsRequestInterval]
            The interval to retrieve events for. Takes precedence over start and end. If undefined, defaults to 24h.

        start : typing.Optional[str]
            The start date and time when to retrieve analytics from. Takes precedence over `interval`.

        end : typing.Optional[str]
            The end date and time when to retrieve analytics from. If not provided, defaults to the current date. Takes precedence over `interval`.

        timezone : typing.Optional[str]
            The IANA time zone code for aligning timeseries granularity (e.g. America/New_York). Defaults to UTC.

        country : typing.Optional[CountryCode]
            The country to retrieve analytics for.

        city : typing.Optional[str]
            The city to retrieve analytics for.

        region : typing.Optional[RegionCode]
            The ISO 3166-2 region code to retrieve analytics for.

        continent : typing.Optional[ContinentCode]
            The continent to retrieve analytics for.

        device : typing.Optional[str]
            The device to retrieve analytics for.

        browser : typing.Optional[str]
            The browser to retrieve analytics for.

        os : typing.Optional[str]
            The OS to retrieve analytics for.

        trigger : typing.Optional[ListEventsRequestTrigger]
            The trigger to retrieve analytics for. If undefined, return both QR and link clicks.

        referer : typing.Optional[str]
            The referer to retrieve analytics for.

        referer_url : typing.Optional[str]
            The full referer URL to retrieve analytics for.

        url : typing.Optional[str]
            The URL to retrieve analytics for.

        tag_id : typing.Optional[str]
            Deprecated. Use `tagIds` instead. The tag ID to retrieve analytics for.

        tag_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            The tag IDs to retrieve analytics for.

        qr : typing.Optional[bool]
            Deprecated. Use the `trigger` field instead. Filter for QR code scans. If true, filter for QR codes only. If false, filter for links only. If undefined, return both.

        root : typing.Optional[bool]
            Filter for root domains. If true, filter for domains only. If false, filter for links only. If undefined, return both.

        page : typing.Optional[float]

        limit : typing.Optional[float]

        order : typing.Optional[ListEventsRequestOrder]

        sort_by : typing.Optional[ListEventsRequestSortBy]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListEventsResponse
            A list of events

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.events.list_events(
                timezone="America/New_York",
                city="New York",
                device="Desktop",
                browser="Chrome",
                os="Windows",
                referer="google.com",
                referer_url="https://dub.co/blog",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_events(
            event=event,
            domain=domain,
            key=key,
            link_id=link_id,
            external_id=external_id,
            interval=interval,
            start=start,
            end=end,
            timezone=timezone,
            country=country,
            city=city,
            region=region,
            continent=continent,
            device=device,
            browser=browser,
            os=os,
            trigger=trigger,
            referer=referer,
            referer_url=referer_url,
            url=url,
            tag_id=tag_id,
            tag_ids=tag_ids,
            qr=qr,
            root=root,
            page=page,
            limit=limit,
            order=order,
            sort_by=sort_by,
            request_options=request_options,
        )
        return _response.data
