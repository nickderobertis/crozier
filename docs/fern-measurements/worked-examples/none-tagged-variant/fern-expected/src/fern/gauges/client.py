

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.gauge_access import GaugeAccess
from .raw_client import AsyncRawGaugesClient, RawGaugesClient


OMIT = typing.cast(typing.Any, ...)


class GaugesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawGaugesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawGaugesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawGaugesClient
        """
        return self._raw_client

    def register_gauge(self, *, access: GaugeAccess, request_options: typing.Optional[RequestOptions] = None) -> bool:
        """
        Parameters
        ----------
        access : GaugeAccess

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        bool
            Registered.

        Examples
        --------
        from fern import FernApi, GaugeAccess_None

        client = FernApi()
        client.gauges.register_gauge(
            access=GaugeAccess_None(),
        )
        """
        _response = self._raw_client.register_gauge(access=access, request_options=request_options)
        return _response.data


class AsyncGaugesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawGaugesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawGaugesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawGaugesClient
        """
        return self._raw_client

    async def register_gauge(
        self, *, access: GaugeAccess, request_options: typing.Optional[RequestOptions] = None
    ) -> bool:
        """
        Parameters
        ----------
        access : GaugeAccess

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        bool
            Registered.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, GaugeAccess_None

        client = AsyncFernApi()


        async def main() -> None:
            await client.gauges.register_gauge(
                access=GaugeAccess_None(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.register_gauge(access=access, request_options=request_options)
        return _response.data
