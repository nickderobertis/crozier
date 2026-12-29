

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.action_response import ActionResponse
from ..types.generic_object import GenericObject
from ..types.measurement_response import MeasurementResponse
from .raw_client import AsyncRawDevicesClient, RawDevicesClient


OMIT = typing.cast(typing.Any, ...)


class DevicesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDevicesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDevicesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDevicesClient
        """
        return self._raw_client

    def scan_for_devices(
        self, home_id: str, *, request: GenericObject, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.devices.scan_for_devices(
            home_id="homeId",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.scan_for_devices(home_id, request=request, request_options=request_options)
        return _response.data

    def cancel_device_scan(
        self, home_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.devices.cancel_device_scan(
            home_id="homeId",
        )
        """
        _response = self._raw_client.cancel_device_scan(home_id, request_options=request_options)
        return _response.data

    def scan_dimmer_remote(
        self,
        home_id: str,
        dimmer_device_id: str,
        *,
        request: GenericObject,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        dimmer_device_id : str
            Eva dimmer device identifier as named by the app route.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.devices.scan_dimmer_remote(
            home_id="homeId",
            dimmer_device_id="dimmer_deviceId",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.scan_dimmer_remote(
            home_id, dimmer_device_id, request=request, request_options=request_options
        )
        return _response.data

    def set_device_attribute(
        self,
        home_id: str,
        device_id: str,
        attribute: str,
        value: str,
        *,
        request: GenericObject,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActionResponse:
        """
        Primary device-control route used by the current Home Assistant
        integration. Attribute names and values are device-specific; discover
        them from the attributes array in GET /homes/{homeId}. Observed dimmer
        names include on and dimLevel. This route changes the live device state.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        device_id : str
            Eva device identifier.

        attribute : str
            Eva device attribute name.

        value : str
            Attribute value encoded as a path segment.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.devices.set_device_attribute(
            home_id="homeId",
            device_id="deviceId",
            attribute="attribute",
            value="value",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.set_device_attribute(
            home_id, device_id, attribute, value, request=request, request_options=request_options
        )
        return _response.data

    def delete_device(
        self,
        home_id: str,
        device_id: str,
        *,
        request: GenericObject,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActionResponse:
        """
        Destructive operation; listed from the app client, not exercised by this integration.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        device_id : str
            Eva device identifier.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.devices.delete_device(
            home_id="homeId",
            device_id="deviceId",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.delete_device(home_id, device_id, request=request, request_options=request_options)
        return _response.data

    def update_device(
        self,
        home_id: str,
        device_id: str,
        *,
        request: GenericObject,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        device_id : str
            Eva device identifier.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.devices.update_device(
            home_id="homeId",
            device_id="deviceId",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.update_device(home_id, device_id, request=request, request_options=request_options)
        return _response.data

    def set_device_attribute_fallback(
        self,
        home_id: str,
        device_id: str,
        attribute: str,
        value: str,
        *,
        request: GenericObject,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActionResponse:
        """
        Fallback route used when the primary POST route returns HTTP 404 or 405.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        device_id : str
            Eva device identifier.

        attribute : str
            Eva device attribute name.

        value : str
            Attribute value encoded as a path segment.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.devices.set_device_attribute_fallback(
            home_id="homeId",
            device_id="deviceId",
            attribute="attribute",
            value="value",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.set_device_attribute_fallback(
            home_id, device_id, attribute, value, request=request, request_options=request_options
        )
        return _response.data

    def create_door_lock_access(
        self,
        home_id: str,
        device_id: str,
        *,
        request: GenericObject,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActionResponse:
        """
        Door-lock access route observed in the app client; not exercised by this integration.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        device_id : str
            Eva device identifier.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.devices.create_door_lock_access(
            home_id="homeId",
            device_id="deviceId",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.create_door_lock_access(
            home_id, device_id, request=request, request_options=request_options
        )
        return _response.data

    def delete_door_lock_access(
        self, home_id: str, device_id: str, access_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Destructive door-lock access operation; listed from the app client, not exercised by this integration.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        device_id : str
            Eva device identifier.

        access_id : str
            Eva door-lock access identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.devices.delete_door_lock_access(
            home_id="homeId",
            device_id="deviceId",
            access_id="accessId",
        )
        """
        _response = self._raw_client.delete_door_lock_access(
            home_id, device_id, access_id, request_options=request_options
        )
        return _response.data

    def update_door_lock_access(
        self,
        home_id: str,
        device_id: str,
        access_id: str,
        *,
        request: GenericObject,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActionResponse:
        """
        Door-lock access route observed in the app client; not exercised by this integration.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        device_id : str
            Eva device identifier.

        access_id : str
            Eva door-lock access identifier.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.devices.update_door_lock_access(
            home_id="homeId",
            device_id="deviceId",
            access_id="accessId",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.update_door_lock_access(
            home_id, device_id, access_id, request=request, request_options=request_options
        )
        return _response.data

    def get_measurements(
        self, home_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MeasurementResponse:
        """
        The app method supplies additional query values; their names and semantics are not fully confirmed yet.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MeasurementResponse
            Measurement payload.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.devices.get_measurements(
            home_id="homeId",
        )
        """
        _response = self._raw_client.get_measurements(home_id, request_options=request_options)
        return _response.data

    def identify_device(
        self,
        home_id: str,
        device_id: str,
        *,
        request: GenericObject,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        device_id : str
            Eva device identifier.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.devices.identify_device(
            home_id="homeId",
            device_id="deviceId",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.identify_device(
            home_id, device_id, request=request, request_options=request_options
        )
        return _response.data

    def update_device_software(
        self,
        home_id: str,
        device_id: str,
        *,
        request: GenericObject,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActionResponse:
        """
        Potentially disruptive operation; listed from the app client, not exercised by this integration.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        device_id : str
            Eva device identifier.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.devices.update_device_software(
            home_id="homeId",
            device_id="deviceId",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.update_device_software(
            home_id, device_id, request=request, request_options=request_options
        )
        return _response.data


class AsyncDevicesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDevicesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDevicesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDevicesClient
        """
        return self._raw_client

    async def scan_for_devices(
        self, home_id: str, *, request: GenericObject, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.devices.scan_for_devices(
                home_id="homeId",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.scan_for_devices(home_id, request=request, request_options=request_options)
        return _response.data

    async def cancel_device_scan(
        self, home_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.devices.cancel_device_scan(
                home_id="homeId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cancel_device_scan(home_id, request_options=request_options)
        return _response.data

    async def scan_dimmer_remote(
        self,
        home_id: str,
        dimmer_device_id: str,
        *,
        request: GenericObject,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        dimmer_device_id : str
            Eva dimmer device identifier as named by the app route.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.devices.scan_dimmer_remote(
                home_id="homeId",
                dimmer_device_id="dimmer_deviceId",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.scan_dimmer_remote(
            home_id, dimmer_device_id, request=request, request_options=request_options
        )
        return _response.data

    async def set_device_attribute(
        self,
        home_id: str,
        device_id: str,
        attribute: str,
        value: str,
        *,
        request: GenericObject,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActionResponse:
        """
        Primary device-control route used by the current Home Assistant
        integration. Attribute names and values are device-specific; discover
        them from the attributes array in GET /homes/{homeId}. Observed dimmer
        names include on and dimLevel. This route changes the live device state.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        device_id : str
            Eva device identifier.

        attribute : str
            Eva device attribute name.

        value : str
            Attribute value encoded as a path segment.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.devices.set_device_attribute(
                home_id="homeId",
                device_id="deviceId",
                attribute="attribute",
                value="value",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_device_attribute(
            home_id, device_id, attribute, value, request=request, request_options=request_options
        )
        return _response.data

    async def delete_device(
        self,
        home_id: str,
        device_id: str,
        *,
        request: GenericObject,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActionResponse:
        """
        Destructive operation; listed from the app client, not exercised by this integration.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        device_id : str
            Eva device identifier.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.devices.delete_device(
                home_id="homeId",
                device_id="deviceId",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_device(
            home_id, device_id, request=request, request_options=request_options
        )
        return _response.data

    async def update_device(
        self,
        home_id: str,
        device_id: str,
        *,
        request: GenericObject,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        device_id : str
            Eva device identifier.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.devices.update_device(
                home_id="homeId",
                device_id="deviceId",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_device(
            home_id, device_id, request=request, request_options=request_options
        )
        return _response.data

    async def set_device_attribute_fallback(
        self,
        home_id: str,
        device_id: str,
        attribute: str,
        value: str,
        *,
        request: GenericObject,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActionResponse:
        """
        Fallback route used when the primary POST route returns HTTP 404 or 405.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        device_id : str
            Eva device identifier.

        attribute : str
            Eva device attribute name.

        value : str
            Attribute value encoded as a path segment.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.devices.set_device_attribute_fallback(
                home_id="homeId",
                device_id="deviceId",
                attribute="attribute",
                value="value",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_device_attribute_fallback(
            home_id, device_id, attribute, value, request=request, request_options=request_options
        )
        return _response.data

    async def create_door_lock_access(
        self,
        home_id: str,
        device_id: str,
        *,
        request: GenericObject,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActionResponse:
        """
        Door-lock access route observed in the app client; not exercised by this integration.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        device_id : str
            Eva device identifier.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.devices.create_door_lock_access(
                home_id="homeId",
                device_id="deviceId",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_door_lock_access(
            home_id, device_id, request=request, request_options=request_options
        )
        return _response.data

    async def delete_door_lock_access(
        self, home_id: str, device_id: str, access_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Destructive door-lock access operation; listed from the app client, not exercised by this integration.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        device_id : str
            Eva device identifier.

        access_id : str
            Eva door-lock access identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.devices.delete_door_lock_access(
                home_id="homeId",
                device_id="deviceId",
                access_id="accessId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_door_lock_access(
            home_id, device_id, access_id, request_options=request_options
        )
        return _response.data

    async def update_door_lock_access(
        self,
        home_id: str,
        device_id: str,
        access_id: str,
        *,
        request: GenericObject,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActionResponse:
        """
        Door-lock access route observed in the app client; not exercised by this integration.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        device_id : str
            Eva device identifier.

        access_id : str
            Eva door-lock access identifier.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.devices.update_door_lock_access(
                home_id="homeId",
                device_id="deviceId",
                access_id="accessId",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_door_lock_access(
            home_id, device_id, access_id, request=request, request_options=request_options
        )
        return _response.data

    async def get_measurements(
        self, home_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MeasurementResponse:
        """
        The app method supplies additional query values; their names and semantics are not fully confirmed yet.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MeasurementResponse
            Measurement payload.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.devices.get_measurements(
                home_id="homeId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_measurements(home_id, request_options=request_options)
        return _response.data

    async def identify_device(
        self,
        home_id: str,
        device_id: str,
        *,
        request: GenericObject,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        device_id : str
            Eva device identifier.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.devices.identify_device(
                home_id="homeId",
                device_id="deviceId",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.identify_device(
            home_id, device_id, request=request, request_options=request_options
        )
        return _response.data

    async def update_device_software(
        self,
        home_id: str,
        device_id: str,
        *,
        request: GenericObject,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActionResponse:
        """
        Potentially disruptive operation; listed from the app client, not exercised by this integration.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        device_id : str
            Eva device identifier.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.devices.update_device_software(
                home_id="homeId",
                device_id="deviceId",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_device_software(
            home_id, device_id, request=request, request_options=request_options
        )
        return _response.data
