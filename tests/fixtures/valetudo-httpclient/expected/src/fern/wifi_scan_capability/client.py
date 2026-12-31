

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawWifiScanCapabilityClient, RawWifiScanCapabilityClient
from .types.get_api_v2robot_capabilities_wifi_scan_capability_response_item import (
    GetApiV2RobotCapabilitiesWifiScanCapabilityResponseItem,
)


class WifiScanCapabilityClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawWifiScanCapabilityClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawWifiScanCapabilityClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawWifiScanCapabilityClient
        """
        return self._raw_client

    def scan_for_wi_fi_networks_may_return_cached_data(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetApiV2RobotCapabilitiesWifiScanCapabilityResponseItem]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetApiV2RobotCapabilitiesWifiScanCapabilityResponseItem]
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.wifi_scan_capability.scan_for_wi_fi_networks_may_return_cached_data()
        """
        _response = self._raw_client.scan_for_wi_fi_networks_may_return_cached_data(request_options=request_options)
        return _response.data

    def get_various_capability_related_properties(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.wifi_scan_capability.get_various_capability_related_properties()
        """
        _response = self._raw_client.get_various_capability_related_properties(request_options=request_options)
        return _response.data


class AsyncWifiScanCapabilityClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawWifiScanCapabilityClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawWifiScanCapabilityClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawWifiScanCapabilityClient
        """
        return self._raw_client

    async def scan_for_wi_fi_networks_may_return_cached_data(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetApiV2RobotCapabilitiesWifiScanCapabilityResponseItem]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetApiV2RobotCapabilitiesWifiScanCapabilityResponseItem]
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
            await client.wifi_scan_capability.scan_for_wi_fi_networks_may_return_cached_data()


        asyncio.run(main())
        """
        _response = await self._raw_client.scan_for_wi_fi_networks_may_return_cached_data(
            request_options=request_options
        )
        return _response.data

    async def get_various_capability_related_properties(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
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
            await client.wifi_scan_capability.get_various_capability_related_properties()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_various_capability_related_properties(request_options=request_options)
        return _response.data
