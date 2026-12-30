

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.event_trigger_config import EventTriggerConfig
from ..types.event_trigger_preview_response import EventTriggerPreviewResponse
from .raw_client import AsyncRawEventTriggersClient, RawEventTriggersClient


OMIT = typing.cast(typing.Any, ...)


class EventTriggersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawEventTriggersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawEventTriggersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawEventTriggersClient
        """
        return self._raw_client

    def preview_filter(
        self, *, trigger_configuration: EventTriggerConfig, request_options: typing.Optional[RequestOptions] = None
    ) -> EventTriggerPreviewResponse:
        """
        **Required scope:** automation:workflows:read

        Parameters
        ----------
        trigger_configuration : EventTriggerConfig

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EventTriggerPreviewResponse


        Examples
        --------
        from fern import EventQuery, EventTriggerConfig_Event, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.event_triggers.preview_filter(
            trigger_configuration=EventTriggerConfig_Event(
                value=EventQuery(
                    query="query",
                ),
            ),
        )
        """
        _response = self._raw_client.preview_filter(
            trigger_configuration=trigger_configuration, request_options=request_options
        )
        return _response.data


class AsyncEventTriggersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawEventTriggersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawEventTriggersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawEventTriggersClient
        """
        return self._raw_client

    async def preview_filter(
        self, *, trigger_configuration: EventTriggerConfig, request_options: typing.Optional[RequestOptions] = None
    ) -> EventTriggerPreviewResponse:
        """
        **Required scope:** automation:workflows:read

        Parameters
        ----------
        trigger_configuration : EventTriggerConfig

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EventTriggerPreviewResponse


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, EventQuery, EventTriggerConfig_Event

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.event_triggers.preview_filter(
                trigger_configuration=EventTriggerConfig_Event(
                    value=EventQuery(
                        query="query",
                    ),
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.preview_filter(
            trigger_configuration=trigger_configuration, request_options=request_options
        )
        return _response.data
