

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.configuration import Configuration
from ..types.input import Input
from .raw_client import AsyncRawConfigApiClient, RawConfigApiClient


class ConfigApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawConfigApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawConfigApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawConfigApiClient
        """
        return self._raw_client

    def get_core_config(self, *, request_options: typing.Optional[RequestOptions] = None) -> Configuration:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Configuration
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.config_api.get_core_config()
        """
        _response = self._raw_client.get_core_config(request_options=request_options)
        return _response.data

    def get_cached_input_config(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[Input]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Input]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.config_api.get_cached_input_config()
        """
        _response = self._raw_client.get_cached_input_config(request_options=request_options)
        return _response.data

    def get_cached_core_config(self, *, request_options: typing.Optional[RequestOptions] = None) -> Configuration:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Configuration
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.config_api.get_cached_core_config()
        """
        _response = self._raw_client.get_cached_core_config(request_options=request_options)
        return _response.data


class AsyncConfigApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawConfigApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawConfigApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawConfigApiClient
        """
        return self._raw_client

    async def get_core_config(self, *, request_options: typing.Optional[RequestOptions] = None) -> Configuration:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Configuration
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.config_api.get_core_config()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_core_config(request_options=request_options)
        return _response.data

    async def get_cached_input_config(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Input]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Input]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.config_api.get_cached_input_config()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_cached_input_config(request_options=request_options)
        return _response.data

    async def get_cached_core_config(self, *, request_options: typing.Optional[RequestOptions] = None) -> Configuration:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Configuration
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.config_api.get_cached_core_config()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_cached_core_config(request_options=request_options)
        return _response.data
