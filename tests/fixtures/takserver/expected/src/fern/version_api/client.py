

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.api_response_server_config import ApiResponseServerConfig
from ..types.version_info import VersionInfo
from .raw_client import AsyncRawVersionApiClient, RawVersionApiClient


class VersionApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawVersionApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawVersionApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawVersionApiClient
        """
        return self._raw_client

    def get_version(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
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

        client = FernApi()
        client.version_api.get_version()
        """
        _response = self._raw_client.get_version(request_options=request_options)
        return _response.data

    def get_version_info(self, *, request_options: typing.Optional[RequestOptions] = None) -> VersionInfo:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VersionInfo
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.version_api.get_version_info()
        """
        _response = self._raw_client.get_version_info(request_options=request_options)
        return _response.data

    def get_version_config(self, *, request_options: typing.Optional[RequestOptions] = None) -> ApiResponseServerConfig:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseServerConfig
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.version_api.get_version_config()
        """
        _response = self._raw_client.get_version_config(request_options=request_options)
        return _response.data

    def get_node_id(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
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

        client = FernApi()
        client.version_api.get_node_id()
        """
        _response = self._raw_client.get_node_id(request_options=request_options)
        return _response.data


class AsyncVersionApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawVersionApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawVersionApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawVersionApiClient
        """
        return self._raw_client

    async def get_version(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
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

        client = AsyncFernApi()


        async def main() -> None:
            await client.version_api.get_version()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_version(request_options=request_options)
        return _response.data

    async def get_version_info(self, *, request_options: typing.Optional[RequestOptions] = None) -> VersionInfo:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VersionInfo
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.version_api.get_version_info()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_version_info(request_options=request_options)
        return _response.data

    async def get_version_config(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseServerConfig:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseServerConfig
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.version_api.get_version_config()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_version_config(request_options=request_options)
        return _response.data

    async def get_node_id(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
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

        client = AsyncFernApi()


        async def main() -> None:
            await client.version_api.get_node_id()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_node_id(request_options=request_options)
        return _response.data
