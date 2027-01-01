

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.health import Health
from ..types.system_info import SystemInfo
from .raw_client import AsyncRawSystemClient, RawSystemClient
from .types.get_system_request_refresh import GetSystemRequestRefresh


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
            The server process is running

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.system.get_health()
        """
        _response = self._raw_client.get_health(request_options=request_options)
        return _response.data

    def get_system(
        self,
        *,
        refresh: typing.Optional[GetSystemRequestRefresh] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SystemInfo:
        """
        Parameters
        ----------
        refresh : typing.Optional[GetSystemRequestRefresh]
            Refresh cached release information when true

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SystemInfo
            Build and release information

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.system.get_system()
        """
        _response = self._raw_client.get_system(refresh=refresh, request_options=request_options)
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
            The server process is running

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.system.get_health()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_health(request_options=request_options)
        return _response.data

    async def get_system(
        self,
        *,
        refresh: typing.Optional[GetSystemRequestRefresh] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SystemInfo:
        """
        Parameters
        ----------
        refresh : typing.Optional[GetSystemRequestRefresh]
            Refresh cached release information when true

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SystemInfo
            Build and release information

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.system.get_system()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_system(refresh=refresh, request_options=request_options)
        return _response.data
