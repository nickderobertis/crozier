

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawInternalClient, RawInternalClient


class InternalClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawInternalClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawInternalClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawInternalClient
        """
        return self._raw_client

    def internal_health(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Dict[str, str]:
        """
        Readiness probe -- confirms the internal API is accepting connections.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, str]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.internal.internal_health()
        """
        _response = self._raw_client.internal_health(request_options=request_options)
        return _response.data

    def receive_worker_event(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Dict[str, str]:
        """
        Receive a single event from the worker and relay to browser clients.

        The ``WorkerBridge`` in the worker process POSTs here instead of
        sending a WebSocket frame.  The payload format matches
        ``WorkerEventEnvelope``.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, str]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.internal.receive_worker_event()
        """
        _response = self._raw_client.receive_worker_event(request_options=request_options)
        return _response.data

    def receive_worker_event_batch(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, str]:
        """
        Receive a batch of events from the worker.

        The ``WorkerBridge`` accumulates events for a short interval then
        POSTs them as a single ``{"events": [...]}`` payload.  Each entry
        has the same shape as a single-event envelope (``thread_id`` +
        ``payload``).

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, str]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.internal.receive_worker_event_batch()
        """
        _response = self._raw_client.receive_worker_event_batch(request_options=request_options)
        return _response.data

    def receive_worker_heartbeat(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, str]:
        """
        Receive a heartbeat from the worker.

        Updates ``app.state`` so the gateway can monitor worker
        liveness without a persistent WebSocket connection.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, str]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.internal.receive_worker_heartbeat()
        """
        _response = self._raw_client.receive_worker_heartbeat(request_options=request_options)
        return _response.data


class AsyncInternalClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawInternalClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawInternalClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawInternalClient
        """
        return self._raw_client

    async def internal_health(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, str]:
        """
        Readiness probe -- confirms the internal API is accepting connections.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, str]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.internal.internal_health()


        asyncio.run(main())
        """
        _response = await self._raw_client.internal_health(request_options=request_options)
        return _response.data

    async def receive_worker_event(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, str]:
        """
        Receive a single event from the worker and relay to browser clients.

        The ``WorkerBridge`` in the worker process POSTs here instead of
        sending a WebSocket frame.  The payload format matches
        ``WorkerEventEnvelope``.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, str]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.internal.receive_worker_event()


        asyncio.run(main())
        """
        _response = await self._raw_client.receive_worker_event(request_options=request_options)
        return _response.data

    async def receive_worker_event_batch(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, str]:
        """
        Receive a batch of events from the worker.

        The ``WorkerBridge`` accumulates events for a short interval then
        POSTs them as a single ``{"events": [...]}`` payload.  Each entry
        has the same shape as a single-event envelope (``thread_id`` +
        ``payload``).

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, str]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.internal.receive_worker_event_batch()


        asyncio.run(main())
        """
        _response = await self._raw_client.receive_worker_event_batch(request_options=request_options)
        return _response.data

    async def receive_worker_heartbeat(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, str]:
        """
        Receive a heartbeat from the worker.

        Updates ``app.state`` so the gateway can monitor worker
        liveness without a persistent WebSocket connection.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, str]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.internal.receive_worker_heartbeat()


        asyncio.run(main())
        """
        _response = await self._raw_client.receive_worker_heartbeat(request_options=request_options)
        return _response.data
