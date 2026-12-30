

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawConsumableMonitoringCapabilityClient, RawConsumableMonitoringCapabilityClient
from .types.get_api_v2robot_capabilities_consumable_monitoring_capability_properties_response import (
    GetApiV2RobotCapabilitiesConsumableMonitoringCapabilityPropertiesResponse,
)
from .types.get_api_v2robot_capabilities_consumable_monitoring_capability_response_item import (
    GetApiV2RobotCapabilitiesConsumableMonitoringCapabilityResponseItem,
)
from .types.put_api_v2robot_capabilities_consumable_monitoring_capability_type_sub_type_request_action import (
    PutApiV2RobotCapabilitiesConsumableMonitoringCapabilityTypeSubTypeRequestAction,
)


OMIT = typing.cast(typing.Any, ...)


class ConsumableMonitoringCapabilityClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawConsumableMonitoringCapabilityClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawConsumableMonitoringCapabilityClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawConsumableMonitoringCapabilityClient
        """
        return self._raw_client

    def get_consumables_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetApiV2RobotCapabilitiesConsumableMonitoringCapabilityResponseItem]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetApiV2RobotCapabilitiesConsumableMonitoringCapabilityResponseItem]
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.consumable_monitoring_capability.get_consumables_status()
        """
        _response = self._raw_client.get_consumables_status(request_options=request_options)
        return _response.data

    def reset_consumable(
        self,
        type: str,
        sub_type: str,
        *,
        action: typing.Optional[PutApiV2RobotCapabilitiesConsumableMonitoringCapabilityTypeSubTypeRequestAction] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        type : str
            Consumable type

        sub_type : str
            Consumable sub-type

        action : typing.Optional[PutApiV2RobotCapabilitiesConsumableMonitoringCapabilityTypeSubTypeRequestAction]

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
        client.consumable_monitoring_capability.reset_consumable(
            type="type",
            sub_type="sub_type",
        )
        """
        _response = self._raw_client.reset_consumable(type, sub_type, action=action, request_options=request_options)
        return _response.data

    def get_various_capability_related_properties(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2RobotCapabilitiesConsumableMonitoringCapabilityPropertiesResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2RobotCapabilitiesConsumableMonitoringCapabilityPropertiesResponse
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.consumable_monitoring_capability.get_various_capability_related_properties()
        """
        _response = self._raw_client.get_various_capability_related_properties(request_options=request_options)
        return _response.data


class AsyncConsumableMonitoringCapabilityClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawConsumableMonitoringCapabilityClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawConsumableMonitoringCapabilityClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawConsumableMonitoringCapabilityClient
        """
        return self._raw_client

    async def get_consumables_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetApiV2RobotCapabilitiesConsumableMonitoringCapabilityResponseItem]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetApiV2RobotCapabilitiesConsumableMonitoringCapabilityResponseItem]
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
            await client.consumable_monitoring_capability.get_consumables_status()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_consumables_status(request_options=request_options)
        return _response.data

    async def reset_consumable(
        self,
        type: str,
        sub_type: str,
        *,
        action: typing.Optional[PutApiV2RobotCapabilitiesConsumableMonitoringCapabilityTypeSubTypeRequestAction] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        type : str
            Consumable type

        sub_type : str
            Consumable sub-type

        action : typing.Optional[PutApiV2RobotCapabilitiesConsumableMonitoringCapabilityTypeSubTypeRequestAction]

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
            await client.consumable_monitoring_capability.reset_consumable(
                type="type",
                sub_type="sub_type",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.reset_consumable(
            type, sub_type, action=action, request_options=request_options
        )
        return _response.data

    async def get_various_capability_related_properties(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2RobotCapabilitiesConsumableMonitoringCapabilityPropertiesResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2RobotCapabilitiesConsumableMonitoringCapabilityPropertiesResponse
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
            await client.consumable_monitoring_capability.get_various_capability_related_properties()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_various_capability_related_properties(request_options=request_options)
        return _response.data
