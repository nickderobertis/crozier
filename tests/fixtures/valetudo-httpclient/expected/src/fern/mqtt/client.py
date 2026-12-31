

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawMqttClient, RawMqttClient
from .types.get_api_v2mqtt_properties_response import GetApiV2MqttPropertiesResponse
from .types.get_api_v2mqtt_status_response import GetApiV2MqttStatusResponse


class MqttClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMqttClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMqttClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMqttClient
        """
        return self._raw_client

    def get_mqtt_controller_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2MqttStatusResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2MqttStatusResponse
            The MQTTControllers current status.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.mqtt.get_mqtt_controller_status()
        """
        _response = self._raw_client.get_mqtt_controller_status(request_options=request_options)
        return _response.data

    def get_mqtt_properties_such_as_the_default_config_values(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2MqttPropertiesResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2MqttPropertiesResponse
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.mqtt.get_mqtt_properties_such_as_the_default_config_values()
        """
        _response = self._raw_client.get_mqtt_properties_such_as_the_default_config_values(
            request_options=request_options
        )
        return _response.data


class AsyncMqttClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMqttClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMqttClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMqttClient
        """
        return self._raw_client

    async def get_mqtt_controller_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2MqttStatusResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2MqttStatusResponse
            The MQTTControllers current status.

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
            await client.mqtt.get_mqtt_controller_status()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_mqtt_controller_status(request_options=request_options)
        return _response.data

    async def get_mqtt_properties_such_as_the_default_config_values(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2MqttPropertiesResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2MqttPropertiesResponse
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
            await client.mqtt.get_mqtt_properties_such_as_the_default_config_values()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_mqtt_properties_such_as_the_default_config_values(
            request_options=request_options
        )
        return _response.data
