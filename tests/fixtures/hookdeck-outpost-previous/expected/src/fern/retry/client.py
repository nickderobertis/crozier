

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.success_response import SuccessResponse
from .raw_client import AsyncRawRetryClient, RawRetryClient


OMIT = typing.cast(typing.Any, ...)


class RetryClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawRetryClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawRetryClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawRetryClient
        """
        return self._raw_client

    def event(
        self, *, event_id: str, destination_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> SuccessResponse:
        """
        Triggers a retry for delivering an event to a destination. The event must exist and the destination must be enabled and match the event's topic.

        When authenticated with a Tenant JWT, only events belonging to that tenant can be retried.
        When authenticated with Admin API Key, events from any tenant can be retried.

        Parameters
        ----------
        event_id : str
            The ID of the event to retry.

        destination_id : str
            The ID of the destination to deliver to.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SuccessResponse
            Retry accepted for processing.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.retry.event(
            event_id="evt_abc123xyz789",
            destination_id="des_webhook_123",
        )
        """
        _response = self._raw_client.event(
            event_id=event_id, destination_id=destination_id, request_options=request_options
        )
        return _response.data


class AsyncRetryClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawRetryClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawRetryClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawRetryClient
        """
        return self._raw_client

    async def event(
        self, *, event_id: str, destination_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> SuccessResponse:
        """
        Triggers a retry for delivering an event to a destination. The event must exist and the destination must be enabled and match the event's topic.

        When authenticated with a Tenant JWT, only events belonging to that tenant can be retried.
        When authenticated with Admin API Key, events from any tenant can be retried.

        Parameters
        ----------
        event_id : str
            The ID of the event to retry.

        destination_id : str
            The ID of the destination to deliver to.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SuccessResponse
            Retry accepted for processing.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.retry.event(
                event_id="evt_abc123xyz789",
                destination_id="des_webhook_123",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.event(
            event_id=event_id, destination_id=destination_id, request_options=request_options
        )
        return _response.data
