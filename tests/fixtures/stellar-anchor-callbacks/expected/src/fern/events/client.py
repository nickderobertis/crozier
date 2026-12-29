

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawEventsClient, RawEventsClient
from .types.event_payload import EventPayload
from .types.event_type import EventType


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

    def post_event(
        self,
        *,
        id: str,
        type: EventType,
        timestamp: dt.datetime,
        payload: EventPayload,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Receive a JSON object representing an event.

        Parameters
        ----------
        id : str

        type : EventType
            The transaction event type. Can be one of the following:
            - `transaction_created` - a transaction was created through the SEP endpoints. The payload is in the `transaction` field.
            - `transaction_status_changed` - the status of a transaction has changed. The payload is in the `transaction` field.
            - `quote_created` - a quote was created via the SEP38 API. The payload is in the `quote` field.

        timestamp : dt.datetime

        payload : EventPayload

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import datetime

        from fern.events import EventPayload, EventType

        from fern import FernApi

        client = FernApi()
        client.events.post_event(
            id="id",
            type=EventType.TRANSACTION_CREATED,
            timestamp=datetime.datetime.fromisoformat(
                "2024-01-15 09:30:00+00:00",
            ),
            payload=EventPayload(),
        )
        """
        _response = self._raw_client.post_event(
            id=id, type=type, timestamp=timestamp, payload=payload, request_options=request_options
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

    async def post_event(
        self,
        *,
        id: str,
        type: EventType,
        timestamp: dt.datetime,
        payload: EventPayload,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Receive a JSON object representing an event.

        Parameters
        ----------
        id : str

        type : EventType
            The transaction event type. Can be one of the following:
            - `transaction_created` - a transaction was created through the SEP endpoints. The payload is in the `transaction` field.
            - `transaction_status_changed` - the status of a transaction has changed. The payload is in the `transaction` field.
            - `quote_created` - a quote was created via the SEP38 API. The payload is in the `quote` field.

        timestamp : dt.datetime

        payload : EventPayload

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio
        import datetime

        from fern.events import EventPayload, EventType

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.events.post_event(
                id="id",
                type=EventType.TRANSACTION_CREATED,
                timestamp=datetime.datetime.fromisoformat(
                    "2024-01-15 09:30:00+00:00",
                ),
                payload=EventPayload(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_event(
            id=id, type=type, timestamp=timestamp, payload=payload, request_options=request_options
        )
        return _response.data
