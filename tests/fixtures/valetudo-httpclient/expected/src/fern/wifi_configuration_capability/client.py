

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawWifiConfigurationCapabilityClient, RawWifiConfigurationCapabilityClient
from .types.get_api_v2robot_capabilities_wifi_configuration_capability_properties_response import (
    GetApiV2RobotCapabilitiesWifiConfigurationCapabilityPropertiesResponse,
)
from .types.get_api_v2robot_capabilities_wifi_configuration_capability_response import (
    GetApiV2RobotCapabilitiesWifiConfigurationCapabilityResponse,
)
from .types.put_api_v2robot_capabilities_wifi_configuration_capability_request_credentials import (
    PutApiV2RobotCapabilitiesWifiConfigurationCapabilityRequestCredentials,
)


OMIT = typing.cast(typing.Any, ...)


class WifiConfigurationCapabilityClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawWifiConfigurationCapabilityClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawWifiConfigurationCapabilityClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawWifiConfigurationCapabilityClient
        """
        return self._raw_client

    def get_current_wireless_radio_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2RobotCapabilitiesWifiConfigurationCapabilityResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2RobotCapabilitiesWifiConfigurationCapabilityResponse
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.wifi_configuration_capability.get_current_wireless_radio_status()
        """
        _response = self._raw_client.get_current_wireless_radio_status(request_options=request_options)
        return _response.data

    def set_new_wireless_radio_configuration(
        self,
        *,
        ssid: typing.Optional[str] = OMIT,
        credentials: typing.Optional[PutApiV2RobotCapabilitiesWifiConfigurationCapabilityRequestCredentials] = OMIT,
        meta_data: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        ssid : typing.Optional[str]
            Wireless network name

        credentials : typing.Optional[PutApiV2RobotCapabilitiesWifiConfigurationCapabilityRequestCredentials]

        meta_data : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern.wifi_configuration_capability import (
            PutApiV2RobotCapabilitiesWifiConfigurationCapabilityRequestCredentials,
        )

        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.wifi_configuration_capability.set_new_wireless_radio_configuration(
            ssid="MySSID",
            credentials=PutApiV2RobotCapabilitiesWifiConfigurationCapabilityRequestCredentials(
                type="wpa2_psk",
                type_specific_settings={"password": "MyPassword"},
            ),
        )
        """
        _response = self._raw_client.set_new_wireless_radio_configuration(
            ssid=ssid, credentials=credentials, meta_data=meta_data, request_options=request_options
        )
        return _response.data

    def get_various_capability_related_properties(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2RobotCapabilitiesWifiConfigurationCapabilityPropertiesResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2RobotCapabilitiesWifiConfigurationCapabilityPropertiesResponse
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.wifi_configuration_capability.get_various_capability_related_properties()
        """
        _response = self._raw_client.get_various_capability_related_properties(request_options=request_options)
        return _response.data


class AsyncWifiConfigurationCapabilityClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawWifiConfigurationCapabilityClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawWifiConfigurationCapabilityClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawWifiConfigurationCapabilityClient
        """
        return self._raw_client

    async def get_current_wireless_radio_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2RobotCapabilitiesWifiConfigurationCapabilityResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2RobotCapabilitiesWifiConfigurationCapabilityResponse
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
            await client.wifi_configuration_capability.get_current_wireless_radio_status()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_current_wireless_radio_status(request_options=request_options)
        return _response.data

    async def set_new_wireless_radio_configuration(
        self,
        *,
        ssid: typing.Optional[str] = OMIT,
        credentials: typing.Optional[PutApiV2RobotCapabilitiesWifiConfigurationCapabilityRequestCredentials] = OMIT,
        meta_data: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        ssid : typing.Optional[str]
            Wireless network name

        credentials : typing.Optional[PutApiV2RobotCapabilitiesWifiConfigurationCapabilityRequestCredentials]

        meta_data : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern.wifi_configuration_capability import (
            PutApiV2RobotCapabilitiesWifiConfigurationCapabilityRequestCredentials,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.wifi_configuration_capability.set_new_wireless_radio_configuration(
                ssid="MySSID",
                credentials=PutApiV2RobotCapabilitiesWifiConfigurationCapabilityRequestCredentials(
                    type="wpa2_psk",
                    type_specific_settings={"password": "MyPassword"},
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_new_wireless_radio_configuration(
            ssid=ssid, credentials=credentials, meta_data=meta_data, request_options=request_options
        )
        return _response.data

    async def get_various_capability_related_properties(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2RobotCapabilitiesWifiConfigurationCapabilityPropertiesResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2RobotCapabilitiesWifiConfigurationCapabilityPropertiesResponse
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
            await client.wifi_configuration_capability.get_various_capability_related_properties()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_various_capability_related_properties(request_options=request_options)
        return _response.data
