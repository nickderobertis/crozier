

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawObservabilityClient, RawObservabilityClient


class ObservabilityClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawObservabilityClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawObservabilityClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawObservabilityClient
        """
        return self._raw_client

    def get_metrics(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Returns Prometheus-format metrics (text/plain exposition format). Includes VoiceBlender-specific metrics and standard Go runtime metrics.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Prometheus text exposition format

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.observability.get_metrics()
        """
        _response = self._raw_client.get_metrics(request_options=request_options)
        return _response.data

    def pprof_index(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Index of available Go runtime profiles. Only available when built with `-tags pprof` (e.g. `go build -tags pprof ./...`).

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            HTML index page listing available profiles

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.observability.pprof_index()
        """
        _response = self._raw_client.pprof_index(request_options=request_options)
        return _response.data

    def pprof_cpu(
        self, *, seconds: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[bytes]:
        """
        30-second CPU profile (duration configurable via ?seconds= query param). Only available when built with `-tags pprof`.

        Parameters
        ----------
        seconds : typing.Optional[int]
            Profile duration in seconds

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            pprof binary profile
        """
        with self._raw_client.pprof_cpu(seconds=seconds, request_options=request_options) as r:
            yield from r.data

    def pprof_heap(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Iterator[bytes]:
        """
        Heap memory snapshot. Only available when built with `-tags pprof`.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            pprof binary profile
        """
        with self._raw_client.pprof_heap(request_options=request_options) as r:
            yield from r.data

    def pprof_goroutine(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Iterator[bytes]:
        """
        All goroutine stack traces. Only available when built with `-tags pprof`.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            pprof binary profile
        """
        with self._raw_client.pprof_goroutine(request_options=request_options) as r:
            yield from r.data


class AsyncObservabilityClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawObservabilityClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawObservabilityClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawObservabilityClient
        """
        return self._raw_client

    async def get_metrics(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Returns Prometheus-format metrics (text/plain exposition format). Includes VoiceBlender-specific metrics and standard Go runtime metrics.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Prometheus text exposition format

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.observability.get_metrics()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_metrics(request_options=request_options)
        return _response.data

    async def pprof_index(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Index of available Go runtime profiles. Only available when built with `-tags pprof` (e.g. `go build -tags pprof ./...`).

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            HTML index page listing available profiles

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.observability.pprof_index()


        asyncio.run(main())
        """
        _response = await self._raw_client.pprof_index(request_options=request_options)
        return _response.data

    async def pprof_cpu(
        self, *, seconds: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
        """
        30-second CPU profile (duration configurable via ?seconds= query param). Only available when built with `-tags pprof`.

        Parameters
        ----------
        seconds : typing.Optional[int]
            Profile duration in seconds

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            pprof binary profile
        """
        async with self._raw_client.pprof_cpu(seconds=seconds, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def pprof_heap(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
        """
        Heap memory snapshot. Only available when built with `-tags pprof`.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            pprof binary profile
        """
        async with self._raw_client.pprof_heap(request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def pprof_goroutine(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
        """
        All goroutine stack traces. Only available when built with `-tags pprof`.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            pprof binary profile
        """
        async with self._raw_client.pprof_goroutine(request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk
