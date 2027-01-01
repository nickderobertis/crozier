

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.health import Health
from ..types.live_event_stream import LiveEventStream
from ..types.operation_attempt import OperationAttempt
from ..types.registered_contract import RegisteredContract
from .raw_client import AsyncRawSystemClient, RawSystemClient


class SystemClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSystemClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSystemClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSystemClient
        """
        return self._raw_client

    def get_health(self, *, request_options: typing.Optional[RequestOptions] = None) -> Health:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Health
            Health and binding information

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.system.get_health()
        """
        _response = self._raw_client.get_health(request_options=request_options)
        return _response.data

    def subscribe_live_events(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[LiveEventStream]:
        """
        Long-lived SSE stream for UI refresh hints. Requires the same authenticated, recognised Entra role as other protected reads. Events contain coarse resource keys only; clients fetch current data through the normal API. There is no event replay.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.Iterator[LiveEventStream]
            SSE stream opened

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        response = client.system.subscribe_live_events()
        for chunk in response:
            yield chunk
        """
        with self._raw_client.subscribe_live_events(request_options=request_options) as r:
            yield from r.data

    def list_registry(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[RegisteredContract]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[RegisteredContract]
            Registered contracts (name -> address); the GlobalRegistry itself is first.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.system.list_registry()
        """
        _response = self._raw_client.list_registry(request_options=request_options)
        return _response.data

    def list_operations(
        self, *, limit: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[OperationAttempt]:
        """
        Parameters
        ----------
        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[OperationAttempt]
            Operation attempts, newest first

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.system.list_operations()
        """
        _response = self._raw_client.list_operations(limit=limit, request_options=request_options)
        return _response.data


class AsyncSystemClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSystemClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSystemClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSystemClient
        """
        return self._raw_client

    async def get_health(self, *, request_options: typing.Optional[RequestOptions] = None) -> Health:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Health
            Health and binding information

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.system.get_health()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_health(request_options=request_options)
        return _response.data

    async def subscribe_live_events(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[LiveEventStream]:
        """
        Long-lived SSE stream for UI refresh hints. Requires the same authenticated, recognised Entra role as other protected reads. Events contain coarse resource keys only; clients fetch current data through the normal API. There is no event replay.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.AsyncIterator[LiveEventStream]
            SSE stream opened

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            response = client.system.subscribe_live_events()
            async for chunk in response:
                yield chunk


        asyncio.run(main())
        """
        async with self._raw_client.subscribe_live_events(request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def list_registry(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[RegisteredContract]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[RegisteredContract]
            Registered contracts (name -> address); the GlobalRegistry itself is first.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.system.list_registry()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_registry(request_options=request_options)
        return _response.data

    async def list_operations(
        self, *, limit: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[OperationAttempt]:
        """
        Parameters
        ----------
        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[OperationAttempt]
            Operation attempts, newest first

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.system.list_operations()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_operations(limit=limit, request_options=request_options)
        return _response.data
