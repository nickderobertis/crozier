

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawNetworkAdvertisementClient, RawNetworkAdvertisementClient
from .types.get_api_v2networkadvertisement_config_response import GetApiV2NetworkadvertisementConfigResponse
from .types.get_api_v2networkadvertisement_properties_response import GetApiV2NetworkadvertisementPropertiesResponse


OMIT = typing.cast(typing.Any, ...)


class NetworkAdvertisementClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawNetworkAdvertisementClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawNetworkAdvertisementClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawNetworkAdvertisementClient
        """
        return self._raw_client

    def get_network_advertisement_manager_configuration(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2NetworkadvertisementConfigResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2NetworkadvertisementConfigResponse
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.network_advertisement.get_network_advertisement_manager_configuration()
        """
        _response = self._raw_client.get_network_advertisement_manager_configuration(request_options=request_options)
        return _response.data

    def update_network_advertisement_manager_configuration(
        self, *, enabled: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        enabled : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.network_advertisement.update_network_advertisement_manager_configuration(
            enabled=True,
        )
        """
        _response = self._raw_client.update_network_advertisement_manager_configuration(
            enabled=enabled, request_options=request_options
        )
        return _response.data

    def get_network_advertisement_properties(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2NetworkadvertisementPropertiesResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2NetworkadvertisementPropertiesResponse
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.network_advertisement.get_network_advertisement_properties()
        """
        _response = self._raw_client.get_network_advertisement_properties(request_options=request_options)
        return _response.data


class AsyncNetworkAdvertisementClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawNetworkAdvertisementClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawNetworkAdvertisementClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawNetworkAdvertisementClient
        """
        return self._raw_client

    async def get_network_advertisement_manager_configuration(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2NetworkadvertisementConfigResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2NetworkadvertisementConfigResponse
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.network_advertisement.get_network_advertisement_manager_configuration()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_network_advertisement_manager_configuration(
            request_options=request_options
        )
        return _response.data

    async def update_network_advertisement_manager_configuration(
        self, *, enabled: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        enabled : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.network_advertisement.update_network_advertisement_manager_configuration(
                enabled=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_network_advertisement_manager_configuration(
            enabled=enabled, request_options=request_options
        )
        return _response.data

    async def get_network_advertisement_properties(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2NetworkadvertisementPropertiesResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2NetworkadvertisementPropertiesResponse
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.network_advertisement.get_network_advertisement_properties()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_network_advertisement_properties(request_options=request_options)
        return _response.data
