

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.device_guid import DeviceGuid
from ..types.matter_config import MatterConfig
from ..types.matter_service import MatterService
from ..types.matter_service_device import MatterServiceDevice
from ..types.product_guid import ProductGuid
from ..types.response_item import ResponseItem
from ..types.service_device_creation_info_device_guid import ServiceDeviceCreationInfoDeviceGuid
from ..types.service_device_guid import ServiceDeviceGuid
from .raw_client import AsyncRawMatterServiceClient, RawMatterServiceClient


OMIT = typing.cast(typing.Any, ...)


class MatterServiceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMatterServiceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMatterServiceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMatterServiceClient
        """
        return self._raw_client

    def services_matter_get(self, *, request_options: typing.Optional[RequestOptions] = None) -> MatterService:
        """
        Get matter infos

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MatterService
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.matter_service.services_matter_get()
        """
        _response = self._raw_client.services_matter_get(request_options=request_options)
        return _response.data

    def services_matter_delete(self, *, request_options: typing.Optional[RequestOptions] = None) -> ResponseItem:
        """
        With this request, matter will be reset to factory settings. This includes resetting all devices

        Parameters
        ----------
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
        client.matter_service.services_matter_delete()
        """
        _response = self._raw_client.services_matter_delete(request_options=request_options)
        return _response.data

    def services_matter_devices_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[MatterServiceDevice]:
        """
        Get Matter Service

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[MatterServiceDevice]
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.matter_service.services_matter_devices_get()
        """
        _response = self._raw_client.services_matter_devices_get(request_options=request_options)
        return _response.data

    def services_matter_devices_post(
        self,
        *,
        product_guid: ProductGuid,
        device_guid: typing.Optional[ServiceDeviceCreationInfoDeviceGuid] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MatterServiceDevice:
        """
        Create Matter Service

        Parameters
        ----------
        product_guid : ProductGuid

        device_guid : typing.Optional[ServiceDeviceCreationInfoDeviceGuid]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MatterServiceDevice
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.matter_service.services_matter_devices_post(
            device_guid="d05e3d91-3dae-49b0-a386-5234449f9655",
            product_guid="2b046bb5-6bcd-4d41-9c5c-01bac63ebc1d",
        )
        """
        _response = self._raw_client.services_matter_devices_post(
            product_guid=product_guid, device_guid=device_guid, request_options=request_options
        )
        return _response.data

    def services_matter_devices_delete(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Remove all Matter Service

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.matter_service.services_matter_devices_delete()
        """
        _response = self._raw_client.services_matter_devices_delete(request_options=request_options)
        return _response.data

    def services_matter_device_get(
        self, service_device_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MatterServiceDevice:
        """
        Get individual matter device

        Parameters
        ----------
        service_device_guid : str
            A virtual device guid.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MatterServiceDevice
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.matter_service.services_matter_device_get(
            service_device_guid="123e4567-e89b-12d3-a456-426614174000",
        )
        """
        _response = self._raw_client.services_matter_device_get(service_device_guid, request_options=request_options)
        return _response.data

    def services_matter_device_put(
        self,
        service_device_guid_: str,
        *,
        product_guid: ProductGuid,
        service_device_guid: ServiceDeviceGuid,
        config: typing.Optional[MatterConfig] = OMIT,
        endpoint_id: typing.Optional[int] = OMIT,
        device_guid: typing.Optional[DeviceGuid] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseItem:
        """
        Update matter device

        Parameters
        ----------
        service_device_guid_ : str
            A virtual device guid.

        product_guid : ProductGuid

        service_device_guid : ServiceDeviceGuid

        config : typing.Optional[MatterConfig]

        endpoint_id : typing.Optional[int]
            Represents the matter endpoint ID (part of the address within the matter network) In this case this represents the primary endpoint Id of a potentially composed device (device spread over multiple endpoints).

        device_guid : typing.Optional[DeviceGuid]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseItem
            Accepted

        Examples
        --------
        from fern import Channels, FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.matter_service.services_matter_device_put(
            service_device_guid_="123e4567-e89b-12d3-a456-426614174000",
            device_guid="d05e3d91-3dae-49b0-a386-5234449f9655",
            product_guid="2b046bb5-6bcd-4d41-9c5c-01bac63ebc1d",
            service_device_guid="10ca150b-e2d8-47e6-a643-37e7a46d30d3",
            config=Channels(
                channels=[
                    {
                        "enabled": True,
                        "endpointId": 13,
                        "features": [{"lift": "enabled", "tilt": "enabled"}],
                        "identifier": "targetPosition",
                    }
                ],
            ),
            endpoint_id=12,
        )
        """
        _response = self._raw_client.services_matter_device_put(
            service_device_guid_,
            product_guid=product_guid,
            service_device_guid=service_device_guid,
            config=config,
            endpoint_id=endpoint_id,
            device_guid=device_guid,
            request_options=request_options,
        )
        return _response.data

    def services_matter_device_delete(
        self, service_device_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResponseItem:
        """
        Delete matter device

        Parameters
        ----------
        service_device_guid : str
            A virtual device guid.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseItem
            Generic Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.matter_service.services_matter_device_delete(
            service_device_guid="123e4567-e89b-12d3-a456-426614174000",
        )
        """
        _response = self._raw_client.services_matter_device_delete(service_device_guid, request_options=request_options)
        return _response.data

    def get_services_matter_devices_service_device_guid_config(
        self, service_device_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MatterConfig:
        """
        Get config information about a specific matter service device.

        Parameters
        ----------
        service_device_guid : str
            A virtual device guid.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MatterConfig
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.matter_service.get_services_matter_devices_service_device_guid_config(
            service_device_guid="123e4567-e89b-12d3-a456-426614174000",
        )
        """
        _response = self._raw_client.get_services_matter_devices_service_device_guid_config(
            service_device_guid, request_options=request_options
        )
        return _response.data

    def put_services_matter_devices_service_device_guid_config(
        self,
        service_device_guid: str,
        *,
        request: MatterConfig,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseItem:
        """
        Change the configuration about a specific matter service device, including the features like latching or momentarySwitch

        Parameters
        ----------
        service_device_guid : str
            A virtual device guid.

        request : MatterConfig

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseItem
            Accepted

        Examples
        --------
        from fern import Channels, FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.matter_service.put_services_matter_devices_service_device_guid_config(
            service_device_guid="123e4567-e89b-12d3-a456-426614174000",
            request=Channels(
                channels=[
                    {
                        "enabled": True,
                        "endpointId": 14,
                        "feature": "latching",
                        "identifier": "inputChannel2",
                    },
                    {
                        "enabled": False,
                        "feature": "latching",
                        "identifier": "inputBridged",
                    },
                    {
                        "enabled": True,
                        "endpointId": 18,
                        "feature": "latching",
                        "identifier": "inputChannel1",
                    },
                ],
            ),
        )
        """
        _response = self._raw_client.put_services_matter_devices_service_device_guid_config(
            service_device_guid, request=request, request_options=request_options
        )
        return _response.data


class AsyncMatterServiceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMatterServiceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMatterServiceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMatterServiceClient
        """
        return self._raw_client

    async def services_matter_get(self, *, request_options: typing.Optional[RequestOptions] = None) -> MatterService:
        """
        Get matter infos

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MatterService
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.matter_service.services_matter_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.services_matter_get(request_options=request_options)
        return _response.data

    async def services_matter_delete(self, *, request_options: typing.Optional[RequestOptions] = None) -> ResponseItem:
        """
        With this request, matter will be reset to factory settings. This includes resetting all devices

        Parameters
        ----------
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
            await client.matter_service.services_matter_delete()


        asyncio.run(main())
        """
        _response = await self._raw_client.services_matter_delete(request_options=request_options)
        return _response.data

    async def services_matter_devices_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[MatterServiceDevice]:
        """
        Get Matter Service

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[MatterServiceDevice]
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.matter_service.services_matter_devices_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.services_matter_devices_get(request_options=request_options)
        return _response.data

    async def services_matter_devices_post(
        self,
        *,
        product_guid: ProductGuid,
        device_guid: typing.Optional[ServiceDeviceCreationInfoDeviceGuid] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MatterServiceDevice:
        """
        Create Matter Service

        Parameters
        ----------
        product_guid : ProductGuid

        device_guid : typing.Optional[ServiceDeviceCreationInfoDeviceGuid]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MatterServiceDevice
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.matter_service.services_matter_devices_post(
                device_guid="d05e3d91-3dae-49b0-a386-5234449f9655",
                product_guid="2b046bb5-6bcd-4d41-9c5c-01bac63ebc1d",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.services_matter_devices_post(
            product_guid=product_guid, device_guid=device_guid, request_options=request_options
        )
        return _response.data

    async def services_matter_devices_delete(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Remove all Matter Service

        Parameters
        ----------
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
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.matter_service.services_matter_devices_delete()


        asyncio.run(main())
        """
        _response = await self._raw_client.services_matter_devices_delete(request_options=request_options)
        return _response.data

    async def services_matter_device_get(
        self, service_device_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MatterServiceDevice:
        """
        Get individual matter device

        Parameters
        ----------
        service_device_guid : str
            A virtual device guid.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MatterServiceDevice
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.matter_service.services_matter_device_get(
                service_device_guid="123e4567-e89b-12d3-a456-426614174000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.services_matter_device_get(
            service_device_guid, request_options=request_options
        )
        return _response.data

    async def services_matter_device_put(
        self,
        service_device_guid_: str,
        *,
        product_guid: ProductGuid,
        service_device_guid: ServiceDeviceGuid,
        config: typing.Optional[MatterConfig] = OMIT,
        endpoint_id: typing.Optional[int] = OMIT,
        device_guid: typing.Optional[DeviceGuid] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseItem:
        """
        Update matter device

        Parameters
        ----------
        service_device_guid_ : str
            A virtual device guid.

        product_guid : ProductGuid

        service_device_guid : ServiceDeviceGuid

        config : typing.Optional[MatterConfig]

        endpoint_id : typing.Optional[int]
            Represents the matter endpoint ID (part of the address within the matter network) In this case this represents the primary endpoint Id of a potentially composed device (device spread over multiple endpoints).

        device_guid : typing.Optional[DeviceGuid]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseItem
            Accepted

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Channels

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.matter_service.services_matter_device_put(
                service_device_guid_="123e4567-e89b-12d3-a456-426614174000",
                device_guid="d05e3d91-3dae-49b0-a386-5234449f9655",
                product_guid="2b046bb5-6bcd-4d41-9c5c-01bac63ebc1d",
                service_device_guid="10ca150b-e2d8-47e6-a643-37e7a46d30d3",
                config=Channels(
                    channels=[
                        {
                            "enabled": True,
                            "endpointId": 13,
                            "features": [{"lift": "enabled", "tilt": "enabled"}],
                            "identifier": "targetPosition",
                        }
                    ],
                ),
                endpoint_id=12,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.services_matter_device_put(
            service_device_guid_,
            product_guid=product_guid,
            service_device_guid=service_device_guid,
            config=config,
            endpoint_id=endpoint_id,
            device_guid=device_guid,
            request_options=request_options,
        )
        return _response.data

    async def services_matter_device_delete(
        self, service_device_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResponseItem:
        """
        Delete matter device

        Parameters
        ----------
        service_device_guid : str
            A virtual device guid.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseItem
            Generic Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.matter_service.services_matter_device_delete(
                service_device_guid="123e4567-e89b-12d3-a456-426614174000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.services_matter_device_delete(
            service_device_guid, request_options=request_options
        )
        return _response.data

    async def get_services_matter_devices_service_device_guid_config(
        self, service_device_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MatterConfig:
        """
        Get config information about a specific matter service device.

        Parameters
        ----------
        service_device_guid : str
            A virtual device guid.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MatterConfig
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.matter_service.get_services_matter_devices_service_device_guid_config(
                service_device_guid="123e4567-e89b-12d3-a456-426614174000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_services_matter_devices_service_device_guid_config(
            service_device_guid, request_options=request_options
        )
        return _response.data

    async def put_services_matter_devices_service_device_guid_config(
        self,
        service_device_guid: str,
        *,
        request: MatterConfig,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseItem:
        """
        Change the configuration about a specific matter service device, including the features like latching or momentarySwitch

        Parameters
        ----------
        service_device_guid : str
            A virtual device guid.

        request : MatterConfig

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseItem
            Accepted

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Channels

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.matter_service.put_services_matter_devices_service_device_guid_config(
                service_device_guid="123e4567-e89b-12d3-a456-426614174000",
                request=Channels(
                    channels=[
                        {
                            "enabled": True,
                            "endpointId": 14,
                            "feature": "latching",
                            "identifier": "inputChannel2",
                        },
                        {
                            "enabled": False,
                            "feature": "latching",
                            "identifier": "inputBridged",
                        },
                        {
                            "enabled": True,
                            "endpointId": 18,
                            "feature": "latching",
                            "identifier": "inputChannel1",
                        },
                    ],
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_services_matter_devices_service_device_guid_config(
            service_device_guid, request=request, request_options=request_options
        )
        return _response.data
