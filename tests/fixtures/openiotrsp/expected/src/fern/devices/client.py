

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.device_status import DeviceStatus
from ..types.eim_status import EimStatus
from ..types.notifications_response import NotificationsResponse
from .raw_client import AsyncRawDevicesClient, RawDevicesClient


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

    def get_associated_eims(self, eid: str, *, request_options: typing.Optional[RequestOptions] = None) -> EimStatus:
        """
        Parameters
        ----------
        eid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EimStatus
            Associated eIM state.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.devices.get_associated_eims(
            eid="eid",
        )
        """
        _response = self._raw_client.get_associated_eims(eid, request_options=request_options)
        return _response.data

    def get_device_status(self, eid: str, *, request_options: typing.Optional[RequestOptions] = None) -> DeviceStatus:
        """
        Returns the eIM persisted view of all known profiles for the requested EID.

        Parameters
        ----------
        eid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeviceStatus
            Device state.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.devices.get_device_status(
            eid="eid",
        )
        """
        _response = self._raw_client.get_device_status(eid, request_options=request_options)
        return _response.data

    def list_device_notifications(
        self, eid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> NotificationsResponse:
        """
        Returns the eIM persisted notification log, keyed by eUICC notification sequence number.

        Parameters
        ----------
        eid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NotificationsResponse
            Device notifications.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.devices.list_device_notifications(
            eid="eid",
        )
        """
        _response = self._raw_client.list_device_notifications(eid, request_options=request_options)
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

    async def get_associated_eims(
        self, eid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EimStatus:
        """
        Parameters
        ----------
        eid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EimStatus
            Associated eIM state.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.devices.get_associated_eims(
                eid="eid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_associated_eims(eid, request_options=request_options)
        return _response.data

    async def get_device_status(
        self, eid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeviceStatus:
        """
        Returns the eIM persisted view of all known profiles for the requested EID.

        Parameters
        ----------
        eid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeviceStatus
            Device state.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.devices.get_device_status(
                eid="eid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_device_status(eid, request_options=request_options)
        return _response.data

    async def list_device_notifications(
        self, eid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> NotificationsResponse:
        """
        Returns the eIM persisted notification log, keyed by eUICC notification sequence number.

        Parameters
        ----------
        eid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NotificationsResponse
            Device notifications.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.devices.list_device_notifications(
                eid="eid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_device_notifications(eid, request_options=request_options)
        return _response.data
