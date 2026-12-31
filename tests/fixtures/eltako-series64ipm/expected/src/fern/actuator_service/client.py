

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.actuator_service_device import ActuatorServiceDevice
from ..types.device_guid import DeviceGuid
from ..types.product_guid import ProductGuid
from ..types.response_item import ResponseItem
from ..types.service_device_guid import ServiceDeviceGuid
from ..types.uuid_ import Uuid
from .raw_client import AsyncRawActuatorServiceClient, RawActuatorServiceClient


OMIT = typing.cast(typing.Any, ...)


class ActuatorServiceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawActuatorServiceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawActuatorServiceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawActuatorServiceClient
        """
        return self._raw_client

    def services_actuator_devices_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ActuatorServiceDevice]:
        """
        Get all actuator hardware configurations. This includes configurations that are currently blocked by active configurations. A hardware configuration becomes active by linking it to a device. Unlinking a device will make the associated hardware available again. The blockedBy field indicates which hardware configuration is blocking the current configuration. This can be used to deactivate the respective hardware configurations in order to activate the desired configuration.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ActuatorServiceDevice]
            Successful response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.actuator_service.services_actuator_devices_get()
        """
        _response = self._raw_client.services_actuator_devices_get(request_options=request_options)
        return _response.data

    def services_actuator_devices_id_get(
        self, hardware_configuration_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActuatorServiceDevice:
        """
        Get individual actuator service device

        Parameters
        ----------
        hardware_configuration_guid : str
            A hardware configuration guid.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActuatorServiceDevice
            Successful response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.actuator_service.services_actuator_devices_id_get(
            hardware_configuration_guid="123e4567-e89b-12d3-a456-426614174000",
        )
        """
        _response = self._raw_client.services_actuator_devices_id_get(
            hardware_configuration_guid, request_options=request_options
        )
        return _response.data

    def services_actuator_device_put(
        self,
        hardware_configuration_guid_: str,
        *,
        product_guid: ProductGuid,
        available: typing.Optional[bool] = OMIT,
        blocked_by: typing.Optional[typing.Sequence[ServiceDeviceGuid]] = OMIT,
        description: typing.Optional[str] = OMIT,
        device_guid: typing.Optional[DeviceGuid] = OMIT,
        hardware_configuration_guid: typing.Optional[Uuid] = OMIT,
        service_device_guid: typing.Optional[ServiceDeviceGuid] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseItem:
        """
        Link or unlink actuator device

        Parameters
        ----------
        hardware_configuration_guid_ : str
            A hardware configuration guid.

        product_guid : ProductGuid

        available : typing.Optional[bool]
            Indicates whether the actuator configuration is available or not

        blocked_by : typing.Optional[typing.Sequence[ServiceDeviceGuid]]
            List of hardware configurations that block this actuator configuration

        description : typing.Optional[str]
            Description of the actuator hardware configuration

        device_guid : typing.Optional[DeviceGuid]

        hardware_configuration_guid : typing.Optional[Uuid]

        service_device_guid : typing.Optional[ServiceDeviceGuid]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseItem
            Accepted

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.actuator_service.services_actuator_device_put(
            hardware_configuration_guid_="123e4567-e89b-12d3-a456-426614174000",
            device_guid="d8829107-8584-4f3c-9749-758ad1d33cb3",
            hardware_configuration_guid="98c1f673-ea65-4596-890a-1d19f445d3b5",
            product_guid="ade276c9-a9a2-41cd-9114-631b8d1177b4",
        )
        """
        _response = self._raw_client.services_actuator_device_put(
            hardware_configuration_guid_,
            product_guid=product_guid,
            available=available,
            blocked_by=blocked_by,
            description=description,
            device_guid=device_guid,
            hardware_configuration_guid=hardware_configuration_guid,
            service_device_guid=service_device_guid,
            request_options=request_options,
        )
        return _response.data

    def services_actuator_device_delete(
        self, hardware_configuration_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResponseItem:
        """
        Deactivate the hardware configuration. This will unlink the device and free its associated hardware resource.

        Parameters
        ----------
        hardware_configuration_guid : str
            A hardware configuration guid.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseItem
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.actuator_service.services_actuator_device_delete(
            hardware_configuration_guid="123e4567-e89b-12d3-a456-426614174000",
        )
        """
        _response = self._raw_client.services_actuator_device_delete(
            hardware_configuration_guid, request_options=request_options
        )
        return _response.data

    def services_actuator_device_patch(
        self,
        hardware_configuration_guid_: str,
        *,
        product_guid: ProductGuid,
        available: typing.Optional[bool] = OMIT,
        blocked_by: typing.Optional[typing.Sequence[ServiceDeviceGuid]] = OMIT,
        description: typing.Optional[str] = OMIT,
        device_guid: typing.Optional[DeviceGuid] = OMIT,
        hardware_configuration_guid: typing.Optional[Uuid] = OMIT,
        service_device_guid: typing.Optional[ServiceDeviceGuid] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseItem:
        """
        Link or unlink actuator device

        Parameters
        ----------
        hardware_configuration_guid_ : str
            A hardware configuration guid.

        product_guid : ProductGuid

        available : typing.Optional[bool]
            Indicates whether the actuator configuration is available or not

        blocked_by : typing.Optional[typing.Sequence[ServiceDeviceGuid]]
            List of hardware configurations that block this actuator configuration

        description : typing.Optional[str]
            Description of the actuator hardware configuration

        device_guid : typing.Optional[DeviceGuid]

        hardware_configuration_guid : typing.Optional[Uuid]

        service_device_guid : typing.Optional[ServiceDeviceGuid]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseItem
            Accepted

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.actuator_service.services_actuator_device_patch(
            hardware_configuration_guid_="123e4567-e89b-12d3-a456-426614174000",
            device_guid="1801ed7a-a927-4d74-ae86-f410b65994e2",
            hardware_configuration_guid="b9b08e4b-cbc8-4168-90d3-91cac4cf1869",
            product_guid="ade276c9-a9a2-41cd-9114-631b8d1177b4",
        )
        """
        _response = self._raw_client.services_actuator_device_patch(
            hardware_configuration_guid_,
            product_guid=product_guid,
            available=available,
            blocked_by=blocked_by,
            description=description,
            device_guid=device_guid,
            hardware_configuration_guid=hardware_configuration_guid,
            service_device_guid=service_device_guid,
            request_options=request_options,
        )
        return _response.data


class AsyncActuatorServiceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawActuatorServiceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawActuatorServiceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawActuatorServiceClient
        """
        return self._raw_client

    async def services_actuator_devices_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ActuatorServiceDevice]:
        """
        Get all actuator hardware configurations. This includes configurations that are currently blocked by active configurations. A hardware configuration becomes active by linking it to a device. Unlinking a device will make the associated hardware available again. The blockedBy field indicates which hardware configuration is blocking the current configuration. This can be used to deactivate the respective hardware configurations in order to activate the desired configuration.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ActuatorServiceDevice]
            Successful response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.actuator_service.services_actuator_devices_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.services_actuator_devices_get(request_options=request_options)
        return _response.data

    async def services_actuator_devices_id_get(
        self, hardware_configuration_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActuatorServiceDevice:
        """
        Get individual actuator service device

        Parameters
        ----------
        hardware_configuration_guid : str
            A hardware configuration guid.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActuatorServiceDevice
            Successful response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.actuator_service.services_actuator_devices_id_get(
                hardware_configuration_guid="123e4567-e89b-12d3-a456-426614174000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.services_actuator_devices_id_get(
            hardware_configuration_guid, request_options=request_options
        )
        return _response.data

    async def services_actuator_device_put(
        self,
        hardware_configuration_guid_: str,
        *,
        product_guid: ProductGuid,
        available: typing.Optional[bool] = OMIT,
        blocked_by: typing.Optional[typing.Sequence[ServiceDeviceGuid]] = OMIT,
        description: typing.Optional[str] = OMIT,
        device_guid: typing.Optional[DeviceGuid] = OMIT,
        hardware_configuration_guid: typing.Optional[Uuid] = OMIT,
        service_device_guid: typing.Optional[ServiceDeviceGuid] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseItem:
        """
        Link or unlink actuator device

        Parameters
        ----------
        hardware_configuration_guid_ : str
            A hardware configuration guid.

        product_guid : ProductGuid

        available : typing.Optional[bool]
            Indicates whether the actuator configuration is available or not

        blocked_by : typing.Optional[typing.Sequence[ServiceDeviceGuid]]
            List of hardware configurations that block this actuator configuration

        description : typing.Optional[str]
            Description of the actuator hardware configuration

        device_guid : typing.Optional[DeviceGuid]

        hardware_configuration_guid : typing.Optional[Uuid]

        service_device_guid : typing.Optional[ServiceDeviceGuid]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseItem
            Accepted

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.actuator_service.services_actuator_device_put(
                hardware_configuration_guid_="123e4567-e89b-12d3-a456-426614174000",
                device_guid="d8829107-8584-4f3c-9749-758ad1d33cb3",
                hardware_configuration_guid="98c1f673-ea65-4596-890a-1d19f445d3b5",
                product_guid="ade276c9-a9a2-41cd-9114-631b8d1177b4",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.services_actuator_device_put(
            hardware_configuration_guid_,
            product_guid=product_guid,
            available=available,
            blocked_by=blocked_by,
            description=description,
            device_guid=device_guid,
            hardware_configuration_guid=hardware_configuration_guid,
            service_device_guid=service_device_guid,
            request_options=request_options,
        )
        return _response.data

    async def services_actuator_device_delete(
        self, hardware_configuration_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResponseItem:
        """
        Deactivate the hardware configuration. This will unlink the device and free its associated hardware resource.

        Parameters
        ----------
        hardware_configuration_guid : str
            A hardware configuration guid.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseItem
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.actuator_service.services_actuator_device_delete(
                hardware_configuration_guid="123e4567-e89b-12d3-a456-426614174000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.services_actuator_device_delete(
            hardware_configuration_guid, request_options=request_options
        )
        return _response.data

    async def services_actuator_device_patch(
        self,
        hardware_configuration_guid_: str,
        *,
        product_guid: ProductGuid,
        available: typing.Optional[bool] = OMIT,
        blocked_by: typing.Optional[typing.Sequence[ServiceDeviceGuid]] = OMIT,
        description: typing.Optional[str] = OMIT,
        device_guid: typing.Optional[DeviceGuid] = OMIT,
        hardware_configuration_guid: typing.Optional[Uuid] = OMIT,
        service_device_guid: typing.Optional[ServiceDeviceGuid] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseItem:
        """
        Link or unlink actuator device

        Parameters
        ----------
        hardware_configuration_guid_ : str
            A hardware configuration guid.

        product_guid : ProductGuid

        available : typing.Optional[bool]
            Indicates whether the actuator configuration is available or not

        blocked_by : typing.Optional[typing.Sequence[ServiceDeviceGuid]]
            List of hardware configurations that block this actuator configuration

        description : typing.Optional[str]
            Description of the actuator hardware configuration

        device_guid : typing.Optional[DeviceGuid]

        hardware_configuration_guid : typing.Optional[Uuid]

        service_device_guid : typing.Optional[ServiceDeviceGuid]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseItem
            Accepted

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.actuator_service.services_actuator_device_patch(
                hardware_configuration_guid_="123e4567-e89b-12d3-a456-426614174000",
                device_guid="1801ed7a-a927-4d74-ae86-f410b65994e2",
                hardware_configuration_guid="b9b08e4b-cbc8-4168-90d3-91cac4cf1869",
                product_guid="ade276c9-a9a2-41cd-9114-631b8d1177b4",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.services_actuator_device_patch(
            hardware_configuration_guid_,
            product_guid=product_guid,
            available=available,
            blocked_by=blocked_by,
            description=description,
            device_guid=device_guid,
            hardware_configuration_guid=hardware_configuration_guid,
            service_device_guid=service_device_guid,
            request_options=request_options,
        )
        return _response.data
