

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.publish_response import PublishResponse
from .raw_client import AsyncRawPublishClient, RawPublishClient


OMIT = typing.cast(typing.Any, ...)


class PublishClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPublishClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPublishClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPublishClient
        """
        return self._raw_client

    def event(
        self,
        *,
        data: typing.Dict[str, typing.Any],
        id: typing.Optional[str] = OMIT,
        tenant_id: typing.Optional[str] = OMIT,
        destination_id: typing.Optional[str] = OMIT,
        topic: typing.Optional[str] = OMIT,
        eligible_for_retry: typing.Optional[bool] = OMIT,
        time: typing.Optional[dt.datetime] = OMIT,
        metadata: typing.Optional[typing.Dict[str, str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PublishResponse:
        """
        Publishes an event to the specified topic, potentially routed to a specific destination. Requires Admin API Key.

        Parameters
        ----------
        data : typing.Dict[str, typing.Any]
            Any JSON payload for the event data.

        id : typing.Optional[str]
            Optional. A unique identifier for the event. If not provided, a ID will be generated.

        tenant_id : typing.Optional[str]
            The ID of the tenant to publish for.

        destination_id : typing.Optional[str]
            Optional. Route event to a specific destination.

        topic : typing.Optional[str]
            Topic name for the event. Required if Outpost has been configured with topics.

        eligible_for_retry : typing.Optional[bool]
            Should event delivery be retried on failure.

        time : typing.Optional[dt.datetime]
            Optional. Custom timestamp for the event. If not provided, defaults to the current time.

        metadata : typing.Optional[typing.Dict[str, str]]
            Any key-value string pairs for metadata.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublishResponse
            Event accepted for publishing. Returns the event ID.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.publish.event(
            id="evt_abc123xyz789",
            tenant_id="tenant_123",
            topic="user.created",
            eligible_for_retry=True,
            metadata={"source": "crm"},
            data={"user_id": "userid", "status": "active"},
        )
        """
        _response = self._raw_client.event(
            data=data,
            id=id,
            tenant_id=tenant_id,
            destination_id=destination_id,
            topic=topic,
            eligible_for_retry=eligible_for_retry,
            time=time,
            metadata=metadata,
            request_options=request_options,
        )
        return _response.data


class AsyncPublishClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPublishClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPublishClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPublishClient
        """
        return self._raw_client

    async def event(
        self,
        *,
        data: typing.Dict[str, typing.Any],
        id: typing.Optional[str] = OMIT,
        tenant_id: typing.Optional[str] = OMIT,
        destination_id: typing.Optional[str] = OMIT,
        topic: typing.Optional[str] = OMIT,
        eligible_for_retry: typing.Optional[bool] = OMIT,
        time: typing.Optional[dt.datetime] = OMIT,
        metadata: typing.Optional[typing.Dict[str, str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PublishResponse:
        """
        Publishes an event to the specified topic, potentially routed to a specific destination. Requires Admin API Key.

        Parameters
        ----------
        data : typing.Dict[str, typing.Any]
            Any JSON payload for the event data.

        id : typing.Optional[str]
            Optional. A unique identifier for the event. If not provided, a ID will be generated.

        tenant_id : typing.Optional[str]
            The ID of the tenant to publish for.

        destination_id : typing.Optional[str]
            Optional. Route event to a specific destination.

        topic : typing.Optional[str]
            Topic name for the event. Required if Outpost has been configured with topics.

        eligible_for_retry : typing.Optional[bool]
            Should event delivery be retried on failure.

        time : typing.Optional[dt.datetime]
            Optional. Custom timestamp for the event. If not provided, defaults to the current time.

        metadata : typing.Optional[typing.Dict[str, str]]
            Any key-value string pairs for metadata.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublishResponse
            Event accepted for publishing. Returns the event ID.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.publish.event(
                id="evt_abc123xyz789",
                tenant_id="tenant_123",
                topic="user.created",
                eligible_for_retry=True,
                metadata={"source": "crm"},
                data={"user_id": "userid", "status": "active"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.event(
            data=data,
            id=id,
            tenant_id=tenant_id,
            destination_id=destination_id,
            topic=topic,
            eligible_for_retry=eligible_for_retry,
            time=time,
            metadata=metadata,
            request_options=request_options,
        )
        return _response.data
