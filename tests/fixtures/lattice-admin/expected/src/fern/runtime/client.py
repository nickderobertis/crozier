

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.runtime_info import RuntimeInfo
from ..types.server_info import ServerInfo
from .raw_client import AsyncRawRuntimeClient, RawRuntimeClient


class RuntimeClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawRuntimeClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawRuntimeClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawRuntimeClient
        """
        return self._raw_client

    def get_server_info(self, *, request_options: typing.Optional[RequestOptions] = None) -> ServerInfo:
        """
        Returns server metadata including version and uptime

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerInfo
            Server information

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.runtime.get_server_info()
        """
        _response = self._raw_client.get_server_info(request_options=request_options)
        return _response.data

    def get_runtime(self, *, request_options: typing.Optional[RequestOptions] = None) -> RuntimeInfo:
        """
        Returns runtime metrics including memory and goroutine counts

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RuntimeInfo
            Runtime information

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.runtime.get_runtime()
        """
        _response = self._raw_client.get_runtime(request_options=request_options)
        return _response.data


class AsyncRuntimeClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawRuntimeClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawRuntimeClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawRuntimeClient
        """
        return self._raw_client

    async def get_server_info(self, *, request_options: typing.Optional[RequestOptions] = None) -> ServerInfo:
        """
        Returns server metadata including version and uptime

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerInfo
            Server information

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.runtime.get_server_info()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_server_info(request_options=request_options)
        return _response.data

    async def get_runtime(self, *, request_options: typing.Optional[RequestOptions] = None) -> RuntimeInfo:
        """
        Returns runtime metrics including memory and goroutine counts

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RuntimeInfo
            Runtime information

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.runtime.get_runtime()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_runtime(request_options=request_options)
        return _response.data
