

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.app_config import AppConfig
from ..types.version_info import VersionInfo
from .raw_client import AsyncRawInformationClient, RawInformationClient


class InformationClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawInformationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawInformationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawInformationClient
        """
        return self._raw_client

    def open_info_version(self, *, request_options: typing.Optional[RequestOptions] = None) -> VersionInfo:
        """
        Returns version information about server application.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VersionInfo
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )
        client.information.open_info_version()
        """
        _response = self._raw_client.open_info_version(request_options=request_options)
        return _response.data

    def open_info_appconfig(self, *, request_options: typing.Optional[RequestOptions] = None) -> AppConfig:
        """
        Return basic information for setting up a web client.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AppConfig
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )
        client.information.open_info_appconfig()
        """
        _response = self._raw_client.open_info_appconfig(request_options=request_options)
        return _response.data


class AsyncInformationClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawInformationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawInformationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawInformationClient
        """
        return self._raw_client

    async def open_info_version(self, *, request_options: typing.Optional[RequestOptions] = None) -> VersionInfo:
        """
        Returns version information about server application.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VersionInfo
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.information.open_info_version()


        asyncio.run(main())
        """
        _response = await self._raw_client.open_info_version(request_options=request_options)
        return _response.data

    async def open_info_appconfig(self, *, request_options: typing.Optional[RequestOptions] = None) -> AppConfig:
        """
        Return basic information for setting up a web client.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AppConfig
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.information.open_info_appconfig()


        asyncio.run(main())
        """
        _response = await self._raw_client.open_info_appconfig(request_options=request_options)
        return _response.data
