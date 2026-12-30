

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.system_info import SystemInfo
from ..types.system_module import SystemModule
from .raw_client import AsyncRawBdkSystemClient, RawBdkSystemClient


class BdkSystemClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawBdkSystemClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawBdkSystemClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawBdkSystemClient
        """
        return self._raw_client

    def get(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Dict[str, str]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, str]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_system.get()
        """
        _response = self._raw_client.get(request_options=request_options)
        return _response.data

    def getecho(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_system.getecho()
        """
        _response = self._raw_client.getecho(request_options=request_options)
        return _response.data

    def getinfo(self, *, request_options: typing.Optional[RequestOptions] = None) -> SystemInfo:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SystemInfo
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_system.getinfo()
        """
        _response = self._raw_client.getinfo(request_options=request_options)
        return _response.data

    def getmodules(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[SystemModule]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SystemModule]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_system.getmodules()
        """
        _response = self._raw_client.getmodules(request_options=request_options)
        return _response.data


class AsyncBdkSystemClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawBdkSystemClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawBdkSystemClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawBdkSystemClient
        """
        return self._raw_client

    async def get(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Dict[str, str]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, str]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_system.get()


        asyncio.run(main())
        """
        _response = await self._raw_client.get(request_options=request_options)
        return _response.data

    async def getecho(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_system.getecho()


        asyncio.run(main())
        """
        _response = await self._raw_client.getecho(request_options=request_options)
        return _response.data

    async def getinfo(self, *, request_options: typing.Optional[RequestOptions] = None) -> SystemInfo:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SystemInfo
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_system.getinfo()


        asyncio.run(main())
        """
        _response = await self._raw_client.getinfo(request_options=request_options)
        return _response.data

    async def getmodules(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[SystemModule]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SystemModule]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_system.getmodules()


        asyncio.run(main())
        """
        _response = await self._raw_client.getmodules(request_options=request_options)
        return _response.data
