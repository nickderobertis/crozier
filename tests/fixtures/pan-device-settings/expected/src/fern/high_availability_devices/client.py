

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawHighAvailabilityDevicesClient, RawHighAvailabilityDevicesClient
from .types.list_ha_devices_response import ListHaDevicesResponse


class HighAvailabilityDevicesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawHighAvailabilityDevicesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawHighAvailabilityDevicesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawHighAvailabilityDevicesClient
        """
        return self._raw_client

    def list_ha_devices(
        self,
        *,
        folder: typing.Optional[str] = None,
        snippet: typing.Optional[str] = None,
        device: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListHaDevicesResponse:
        """
        Retrieve a list of high availability devices.

        Parameters
        ----------
        folder : typing.Optional[str]
            The folder in which the resource is defined

        snippet : typing.Optional[str]
            The snippet in which the resource is defined

        device : typing.Optional[str]
            The device in which the resource is defined

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListHaDevicesResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.high_availability_devices.list_ha_devices()
        """
        _response = self._raw_client.list_ha_devices(
            folder=folder, snippet=snippet, device=device, request_options=request_options
        )
        return _response.data


class AsyncHighAvailabilityDevicesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawHighAvailabilityDevicesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawHighAvailabilityDevicesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawHighAvailabilityDevicesClient
        """
        return self._raw_client

    async def list_ha_devices(
        self,
        *,
        folder: typing.Optional[str] = None,
        snippet: typing.Optional[str] = None,
        device: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListHaDevicesResponse:
        """
        Retrieve a list of high availability devices.

        Parameters
        ----------
        folder : typing.Optional[str]
            The folder in which the resource is defined

        snippet : typing.Optional[str]
            The snippet in which the resource is defined

        device : typing.Optional[str]
            The device in which the resource is defined

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListHaDevicesResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.high_availability_devices.list_ha_devices()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_ha_devices(
            folder=folder, snippet=snippet, device=device, request_options=request_options
        )
        return _response.data
