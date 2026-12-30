

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.health_check import HealthCheck
from .raw_client import AsyncRawMiscellaneousClient, RawMiscellaneousClient


class MiscellaneousClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMiscellaneousClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMiscellaneousClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMiscellaneousClient
        """
        return self._raw_client

    def get_health_check(self, *, request_options: typing.Optional[RequestOptions] = None) -> HealthCheck:
        """
        healthcheck endpoint

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HealthCheck
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.miscellaneous.get_health_check()
        """
        _response = self._raw_client.get_health_check(request_options=request_options)
        return _response.data

    def home(self, *, request_options: typing.Optional[RequestOptions] = None) -> HealthCheck:
        """
        homepage endpoint

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HealthCheck
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.miscellaneous.home()
        """
        _response = self._raw_client.home(request_options=request_options)
        return _response.data


class AsyncMiscellaneousClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMiscellaneousClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMiscellaneousClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMiscellaneousClient
        """
        return self._raw_client

    async def get_health_check(self, *, request_options: typing.Optional[RequestOptions] = None) -> HealthCheck:
        """
        healthcheck endpoint

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HealthCheck
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.miscellaneous.get_health_check()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_health_check(request_options=request_options)
        return _response.data

    async def home(self, *, request_options: typing.Optional[RequestOptions] = None) -> HealthCheck:
        """
        homepage endpoint

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HealthCheck
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.miscellaneous.home()


        asyncio.run(main())
        """
        _response = await self._raw_client.home(request_options=request_options)
        return _response.data
