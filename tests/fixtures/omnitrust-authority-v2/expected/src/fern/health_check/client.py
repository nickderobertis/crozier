

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.health_dto import HealthDto
from .raw_client import AsyncRawHealthCheckClient, RawHealthCheckClient


class HealthCheckClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawHealthCheckClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawHealthCheckClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawHealthCheckClient
        """
        return self._raw_client

    def check_health(self, *, request_options: typing.Optional[RequestOptions] = None) -> HealthDto:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HealthDto
            Health check completed successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.health_check.check_health()
        """
        _response = self._raw_client.check_health(request_options=request_options)
        return _response.data


class AsyncHealthCheckClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawHealthCheckClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawHealthCheckClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawHealthCheckClient
        """
        return self._raw_client

    async def check_health(self, *, request_options: typing.Optional[RequestOptions] = None) -> HealthDto:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HealthDto
            Health check completed successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.health_check.check_health()


        asyncio.run(main())
        """
        _response = await self._raw_client.check_health(request_options=request_options)
        return _response.data
