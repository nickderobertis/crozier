

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.device_guid import DeviceGuid
from ..types.en_ocean_bridge_direction import EnOceanBridgeDirection
from ..types.en_ocean_configuration import EnOceanConfiguration
from ..types.en_ocean_eur_id import EnOceanEurId
from ..types.en_ocean_scan_result import EnOceanScanResult
from ..types.en_ocean_service_device import EnOceanServiceDevice
from ..types.en_ocean_status import EnOceanStatus
from ..types.product_guid import ProductGuid
from ..types.response_item import ResponseItem
from ..types.service_device_creation_info_device_guid import ServiceDeviceCreationInfoDeviceGuid
from ..types.service_device_guid import ServiceDeviceGuid
from .raw_client import AsyncRawEnOceanServiceClient, RawEnOceanServiceClient


OMIT = typing.cast(typing.Any, ...)


class EnOceanServiceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawEnOceanServiceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawEnOceanServiceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawEnOceanServiceClient
        """
        return self._raw_client

    def services_enocean_config_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EnOceanConfiguration:
        """
        Get EnOcean configuration, which holds information about the enOcean repeater setting.

        The `repeaterMode` can be `on` or `off`.

        The `repeaterLevel` can be `off`, `oneLevel` or `twolevel`.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnOceanConfiguration
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.en_ocean_service.services_enocean_config_get()
        """
        _response = self._raw_client.services_enocean_config_get(request_options=request_options)
        return _response.data

    def services_enocean_config_put(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EnOceanConfiguration:
        """
        Update EnOcean configuration

        The `repeaterMode` can be `on` or `off`.

        The `repeaterLevel` can be `off`, `oneLevel` or `twolevel`.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnOceanConfiguration
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.en_ocean_service.services_enocean_config_put()
        """
        _response = self._raw_client.services_enocean_config_put(request_options=request_options)
        return _response.data

    def services_enocean_config_delete(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Reset EnOcean configuration.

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
        client.en_ocean_service.services_enocean_config_delete()
        """
        _response = self._raw_client.services_enocean_config_delete(request_options=request_options)
        return _response.data

    def services_enocean_config_patch(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EnOceanConfiguration:
        """
        Update EnOcean configuration

        The `repeaterMode` can be `on` or `off`.

        The `repeaterLevel` can be `off`, `oneLevel` or `twolevel`.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnOceanConfiguration
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.en_ocean_service.services_enocean_config_patch()
        """
        _response = self._raw_client.services_enocean_config_patch(request_options=request_options)
        return _response.data

    def services_enocean_devices_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[EnOceanServiceDevice]:
        """
        Get all En0cean service devices

        [EnOcean - Sustainable IoT](https://www.enocean.com/en/)

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[EnOceanServiceDevice]
            Successful response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.en_ocean_service.services_enocean_devices_get()
        """
        _response = self._raw_client.services_enocean_devices_get(request_options=request_options)
        return _response.data

    def services_enocean_devices_post(
        self,
        *,
        product_guid: ProductGuid,
        eur_id: typing.Optional[EnOceanEurId] = OMIT,
        device_guid: typing.Optional[ServiceDeviceCreationInfoDeviceGuid] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EnOceanServiceDevice:
        """
        Create a new EnOcean service device.
        Currently up to 30 EnOcean Radio Ids can be paired.
        See the /services/enocean/status endpoint for more information.
        You will get a 400 response if you try to pair more than 30 devices.

        Parameters
        ----------
        product_guid : ProductGuid

        eur_id : typing.Optional[EnOceanEurId]

        device_guid : typing.Optional[ServiceDeviceCreationInfoDeviceGuid]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnOceanServiceDevice
            Successful response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.en_ocean_service.services_enocean_devices_post(
            device_guid="",
            product_guid="656829b2-4120-4c46-8e6b-221e5de200af",
            eur_id=4276495684.0,
        )
        """
        _response = self._raw_client.services_enocean_devices_post(
            product_guid=product_guid, eur_id=eur_id, device_guid=device_guid, request_options=request_options
        )
        return _response.data

    def services_enocean_devices_delete(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete all EnOcean Service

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
        client.en_ocean_service.services_enocean_devices_delete()
        """
        _response = self._raw_client.services_enocean_devices_delete(request_options=request_options)
        return _response.data

    def services_enocean_devices_id_get(
        self, service_device_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EnOceanServiceDevice:
        """
        Get individual enOcean service device

        Parameters
        ----------
        service_device_guid : str
            A virtual device guid.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnOceanServiceDevice
            Successful response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.en_ocean_service.services_enocean_devices_id_get(
            service_device_guid="123e4567-e89b-12d3-a456-426614174000",
        )
        """
        _response = self._raw_client.services_enocean_devices_id_get(
            service_device_guid, request_options=request_options
        )
        return _response.data

    def services_enocean_device_put(
        self,
        service_device_guid_: str,
        *,
        bridge_direction: EnOceanBridgeDirection,
        eur_id: EnOceanEurId,
        product_guid: ProductGuid,
        service_device_guid: ServiceDeviceGuid,
        config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        last_seen: typing.Optional[dt.datetime] = OMIT,
        signal_strength: typing.Optional[float] = OMIT,
        device_guid: typing.Optional[DeviceGuid] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseItem:
        """
        Update enocean device

        With the configuration "orientation", the enOcean device's orientation can be set.

        Possible orientation values are:
        * `"auto"`
        * `"clockwise0"`
        * `"clockwise90"`
        * `"clockwise180"`
        * `"clockwise270"`

        Parameters
        ----------
        service_device_guid_ : str
            A virtual device guid.

        bridge_direction : EnOceanBridgeDirection

        eur_id : EnOceanEurId

        product_guid : ProductGuid

        service_device_guid : ServiceDeviceGuid

        config : typing.Optional[typing.Dict[str, typing.Any]]
            Configuration of the EnOcean service device.

        last_seen : typing.Optional[dt.datetime]
            Last time the device was seen

        signal_strength : typing.Optional[float]
            Signal strength of the EnOcean device

        device_guid : typing.Optional[DeviceGuid]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseItem
            Accepted

        Examples
        --------
        import datetime

        from fern import EnOceanBridgeDirection, FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.en_ocean_service.services_enocean_device_put(
            service_device_guid_="123e4567-e89b-12d3-a456-426614174000",
            device_guid="b72726c9-0a5c-409f-bde1-0a8bb7c205cd",
            product_guid="656829b2-4120-4c46-8e6b-221e5de200af",
            service_device_guid="f765f427-95c4-4e81-a37b-f78bf528193d",
            bridge_direction=EnOceanBridgeDirection.INGRESS,
            config={"orientation": "auto"},
            eur_id=4276495684.0,
            last_seen=datetime.datetime.fromisoformat(
                "1970-01-01 00:00:00+00:00",
            ),
        )
        """
        _response = self._raw_client.services_enocean_device_put(
            service_device_guid_,
            bridge_direction=bridge_direction,
            eur_id=eur_id,
            product_guid=product_guid,
            service_device_guid=service_device_guid,
            config=config,
            last_seen=last_seen,
            signal_strength=signal_strength,
            device_guid=device_guid,
            request_options=request_options,
        )
        return _response.data

    def services_enocean_devices_id_delete(
        self, service_device_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete an individual enOcean service device

        Parameters
        ----------
        service_device_guid : str
            A virtual device guid.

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
        client.en_ocean_service.services_enocean_devices_id_delete(
            service_device_guid="123e4567-e89b-12d3-a456-426614174000",
        )
        """
        _response = self._raw_client.services_enocean_devices_id_delete(
            service_device_guid, request_options=request_options
        )
        return _response.data

    def services_enocean_devices_id_config_get(
        self, service_device_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Get individual enOcean service device custom configuration

        Parameters
        ----------
        service_device_guid : str
            A virtual device guid.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.en_ocean_service.services_enocean_devices_id_config_get(
            service_device_guid="123e4567-e89b-12d3-a456-426614174000",
        )
        """
        _response = self._raw_client.services_enocean_devices_id_config_get(
            service_device_guid, request_options=request_options
        )
        return _response.data

    def services_enocean_device_config_put(
        self,
        service_device_guid: str,
        *,
        request: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EnOceanServiceDevice:
        """
        Update enocean device configuration

        Parameters
        ----------
        service_device_guid : str
            A virtual device guid.

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnOceanServiceDevice
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.en_ocean_service.services_enocean_device_config_put(
            service_device_guid="123e4567-e89b-12d3-a456-426614174000",
            request={"orientation": "clockwise180"},
        )
        """
        _response = self._raw_client.services_enocean_device_config_put(
            service_device_guid, request=request, request_options=request_options
        )
        return _response.data

    def services_enocean_scan_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[EnOceanScanResult]:
        """
        Get results of scan procedure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[EnOceanScanResult]
            Successful response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.en_ocean_service.services_enocean_scan_get()
        """
        _response = self._raw_client.services_enocean_scan_get(request_options=request_options)
        return _response.data

    def services_enocean_scan_post(
        self, *, duration: typing.Optional[int] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> ResponseItem:
        """
        Initiate scan procedure for enocean teach-in devices

        The request body contains the scan duration in seconds.

        The minimum scan duration is 15 seconds.

        Parameters
        ----------
        duration : typing.Optional[int]
            Duration of the scan in seconds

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
        client.en_ocean_service.services_enocean_scan_post(
            duration=60,
        )
        """
        _response = self._raw_client.services_enocean_scan_post(duration=duration, request_options=request_options)
        return _response.data

    def services_enocean_status_get(self, *, request_options: typing.Optional[RequestOptions] = None) -> EnOceanStatus:
        """
        Get EnOcean status

        If the EnOcean module has been found, it's 200 "health": "ok".
        Otherwise the EnOcean endpoint is deactivated and the response is 404.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnOceanStatus
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.en_ocean_service.services_enocean_status_get()
        """
        _response = self._raw_client.services_enocean_status_get(request_options=request_options)
        return _response.data


class AsyncEnOceanServiceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawEnOceanServiceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawEnOceanServiceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawEnOceanServiceClient
        """
        return self._raw_client

    async def services_enocean_config_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EnOceanConfiguration:
        """
        Get EnOcean configuration, which holds information about the enOcean repeater setting.

        The `repeaterMode` can be `on` or `off`.

        The `repeaterLevel` can be `off`, `oneLevel` or `twolevel`.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnOceanConfiguration
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.en_ocean_service.services_enocean_config_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.services_enocean_config_get(request_options=request_options)
        return _response.data

    async def services_enocean_config_put(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EnOceanConfiguration:
        """
        Update EnOcean configuration

        The `repeaterMode` can be `on` or `off`.

        The `repeaterLevel` can be `off`, `oneLevel` or `twolevel`.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnOceanConfiguration
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.en_ocean_service.services_enocean_config_put()


        asyncio.run(main())
        """
        _response = await self._raw_client.services_enocean_config_put(request_options=request_options)
        return _response.data

    async def services_enocean_config_delete(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Reset EnOcean configuration.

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
            await client.en_ocean_service.services_enocean_config_delete()


        asyncio.run(main())
        """
        _response = await self._raw_client.services_enocean_config_delete(request_options=request_options)
        return _response.data

    async def services_enocean_config_patch(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EnOceanConfiguration:
        """
        Update EnOcean configuration

        The `repeaterMode` can be `on` or `off`.

        The `repeaterLevel` can be `off`, `oneLevel` or `twolevel`.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnOceanConfiguration
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.en_ocean_service.services_enocean_config_patch()


        asyncio.run(main())
        """
        _response = await self._raw_client.services_enocean_config_patch(request_options=request_options)
        return _response.data

    async def services_enocean_devices_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[EnOceanServiceDevice]:
        """
        Get all En0cean service devices

        [EnOcean - Sustainable IoT](https://www.enocean.com/en/)

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[EnOceanServiceDevice]
            Successful response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.en_ocean_service.services_enocean_devices_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.services_enocean_devices_get(request_options=request_options)
        return _response.data

    async def services_enocean_devices_post(
        self,
        *,
        product_guid: ProductGuid,
        eur_id: typing.Optional[EnOceanEurId] = OMIT,
        device_guid: typing.Optional[ServiceDeviceCreationInfoDeviceGuid] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EnOceanServiceDevice:
        """
        Create a new EnOcean service device.
        Currently up to 30 EnOcean Radio Ids can be paired.
        See the /services/enocean/status endpoint for more information.
        You will get a 400 response if you try to pair more than 30 devices.

        Parameters
        ----------
        product_guid : ProductGuid

        eur_id : typing.Optional[EnOceanEurId]

        device_guid : typing.Optional[ServiceDeviceCreationInfoDeviceGuid]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnOceanServiceDevice
            Successful response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.en_ocean_service.services_enocean_devices_post(
                device_guid="",
                product_guid="656829b2-4120-4c46-8e6b-221e5de200af",
                eur_id=4276495684.0,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.services_enocean_devices_post(
            product_guid=product_guid, eur_id=eur_id, device_guid=device_guid, request_options=request_options
        )
        return _response.data

    async def services_enocean_devices_delete(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete all EnOcean Service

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
            await client.en_ocean_service.services_enocean_devices_delete()


        asyncio.run(main())
        """
        _response = await self._raw_client.services_enocean_devices_delete(request_options=request_options)
        return _response.data

    async def services_enocean_devices_id_get(
        self, service_device_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EnOceanServiceDevice:
        """
        Get individual enOcean service device

        Parameters
        ----------
        service_device_guid : str
            A virtual device guid.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnOceanServiceDevice
            Successful response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.en_ocean_service.services_enocean_devices_id_get(
                service_device_guid="123e4567-e89b-12d3-a456-426614174000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.services_enocean_devices_id_get(
            service_device_guid, request_options=request_options
        )
        return _response.data

    async def services_enocean_device_put(
        self,
        service_device_guid_: str,
        *,
        bridge_direction: EnOceanBridgeDirection,
        eur_id: EnOceanEurId,
        product_guid: ProductGuid,
        service_device_guid: ServiceDeviceGuid,
        config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        last_seen: typing.Optional[dt.datetime] = OMIT,
        signal_strength: typing.Optional[float] = OMIT,
        device_guid: typing.Optional[DeviceGuid] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseItem:
        """
        Update enocean device

        With the configuration "orientation", the enOcean device's orientation can be set.

        Possible orientation values are:
        * `"auto"`
        * `"clockwise0"`
        * `"clockwise90"`
        * `"clockwise180"`
        * `"clockwise270"`

        Parameters
        ----------
        service_device_guid_ : str
            A virtual device guid.

        bridge_direction : EnOceanBridgeDirection

        eur_id : EnOceanEurId

        product_guid : ProductGuid

        service_device_guid : ServiceDeviceGuid

        config : typing.Optional[typing.Dict[str, typing.Any]]
            Configuration of the EnOcean service device.

        last_seen : typing.Optional[dt.datetime]
            Last time the device was seen

        signal_strength : typing.Optional[float]
            Signal strength of the EnOcean device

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
        import datetime

        from fern import AsyncFernApi, EnOceanBridgeDirection

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.en_ocean_service.services_enocean_device_put(
                service_device_guid_="123e4567-e89b-12d3-a456-426614174000",
                device_guid="b72726c9-0a5c-409f-bde1-0a8bb7c205cd",
                product_guid="656829b2-4120-4c46-8e6b-221e5de200af",
                service_device_guid="f765f427-95c4-4e81-a37b-f78bf528193d",
                bridge_direction=EnOceanBridgeDirection.INGRESS,
                config={"orientation": "auto"},
                eur_id=4276495684.0,
                last_seen=datetime.datetime.fromisoformat(
                    "1970-01-01 00:00:00+00:00",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.services_enocean_device_put(
            service_device_guid_,
            bridge_direction=bridge_direction,
            eur_id=eur_id,
            product_guid=product_guid,
            service_device_guid=service_device_guid,
            config=config,
            last_seen=last_seen,
            signal_strength=signal_strength,
            device_guid=device_guid,
            request_options=request_options,
        )
        return _response.data

    async def services_enocean_devices_id_delete(
        self, service_device_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete an individual enOcean service device

        Parameters
        ----------
        service_device_guid : str
            A virtual device guid.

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
            await client.en_ocean_service.services_enocean_devices_id_delete(
                service_device_guid="123e4567-e89b-12d3-a456-426614174000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.services_enocean_devices_id_delete(
            service_device_guid, request_options=request_options
        )
        return _response.data

    async def services_enocean_devices_id_config_get(
        self, service_device_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Get individual enOcean service device custom configuration

        Parameters
        ----------
        service_device_guid : str
            A virtual device guid.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.en_ocean_service.services_enocean_devices_id_config_get(
                service_device_guid="123e4567-e89b-12d3-a456-426614174000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.services_enocean_devices_id_config_get(
            service_device_guid, request_options=request_options
        )
        return _response.data

    async def services_enocean_device_config_put(
        self,
        service_device_guid: str,
        *,
        request: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EnOceanServiceDevice:
        """
        Update enocean device configuration

        Parameters
        ----------
        service_device_guid : str
            A virtual device guid.

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnOceanServiceDevice
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.en_ocean_service.services_enocean_device_config_put(
                service_device_guid="123e4567-e89b-12d3-a456-426614174000",
                request={"orientation": "clockwise180"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.services_enocean_device_config_put(
            service_device_guid, request=request, request_options=request_options
        )
        return _response.data

    async def services_enocean_scan_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[EnOceanScanResult]:
        """
        Get results of scan procedure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[EnOceanScanResult]
            Successful response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.en_ocean_service.services_enocean_scan_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.services_enocean_scan_get(request_options=request_options)
        return _response.data

    async def services_enocean_scan_post(
        self, *, duration: typing.Optional[int] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> ResponseItem:
        """
        Initiate scan procedure for enocean teach-in devices

        The request body contains the scan duration in seconds.

        The minimum scan duration is 15 seconds.

        Parameters
        ----------
        duration : typing.Optional[int]
            Duration of the scan in seconds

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
            await client.en_ocean_service.services_enocean_scan_post(
                duration=60,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.services_enocean_scan_post(
            duration=duration, request_options=request_options
        )
        return _response.data

    async def services_enocean_status_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EnOceanStatus:
        """
        Get EnOcean status

        If the EnOcean module has been found, it's 200 "health": "ok".
        Otherwise the EnOcean endpoint is deactivated and the response is 404.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnOceanStatus
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.en_ocean_service.services_enocean_status_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.services_enocean_status_get(request_options=request_options)
        return _response.data
