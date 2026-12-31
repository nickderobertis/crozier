

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.device_redistribution_collector import DeviceRedistributionCollector
from .raw_client import (
    AsyncRawDeviceRedistributionCollectorSettingsClient,
    RawDeviceRedistributionCollectorSettingsClient,
)


OMIT = typing.cast(typing.Any, ...)


class DeviceRedistributionCollectorSettingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDeviceRedistributionCollectorSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDeviceRedistributionCollectorSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDeviceRedistributionCollectorSettingsClient
        """
        return self._raw_client

    def list_device_redistribution_collector_settings(
        self,
        *,
        folder: typing.Optional[str] = None,
        snippet: typing.Optional[str] = None,
        device: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[DeviceRedistributionCollector]:
        """
        Retrieve a list of device redistribution collector settings.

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
        typing.List[DeviceRedistributionCollector]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.device_redistribution_collector_settings.list_device_redistribution_collector_settings()
        """
        _response = self._raw_client.list_device_redistribution_collector_settings(
            folder=folder, snippet=snippet, device=device, request_options=request_options
        )
        return _response.data

    def create_device_redistribution_collector_settings(
        self, *, request: DeviceRedistributionCollector, request_options: typing.Optional[RequestOptions] = None
    ) -> DeviceRedistributionCollector:
        """
        Create new device redistribution collector settings.

        Parameters
        ----------
        request : DeviceRedistributionCollector

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeviceRedistributionCollector
            Created

        Examples
        --------
        from fern import DeviceRedistributionCollectorFolder, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.device_redistribution_collector_settings.create_device_redistribution_collector_settings(
            request=DeviceRedistributionCollectorFolder(
                folder="My Folder",
            ),
        )
        """
        _response = self._raw_client.create_device_redistribution_collector_settings(
            request=request, request_options=request_options
        )
        return _response.data

    def get_device_redistribution_collector_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeviceRedistributionCollector:
        """
        Retrieve existing device redistribution collector settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeviceRedistributionCollector
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.device_redistribution_collector_settings.get_device_redistribution_collector_settings_by_id(
            id="123e4567-e89b-12d3-a456-426655440000",
        )
        """
        _response = self._raw_client.get_device_redistribution_collector_settings_by_id(
            id, request_options=request_options
        )
        return _response.data

    def update_device_redistribution_collector_settings_by_id(
        self,
        id: str,
        *,
        request: DeviceRedistributionCollector,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DeviceRedistributionCollector:
        """
        Update the device redistribution collector settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request : DeviceRedistributionCollector

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeviceRedistributionCollector
            OK

        Examples
        --------
        from fern import DeviceRedistributionCollectorFolder, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.device_redistribution_collector_settings.update_device_redistribution_collector_settings_by_id(
            id="123e4567-e89b-12d3-a456-426655440000",
            request=DeviceRedistributionCollectorFolder(
                folder="My Folder",
            ),
        )
        """
        _response = self._raw_client.update_device_redistribution_collector_settings_by_id(
            id, request=request, request_options=request_options
        )
        return _response.data

    def delete_device_redistribution_collector_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete the device redistribution collector settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.device_redistribution_collector_settings.delete_device_redistribution_collector_settings_by_id(
            id="123e4567-e89b-12d3-a456-426655440000",
        )
        """
        _response = self._raw_client.delete_device_redistribution_collector_settings_by_id(
            id, request_options=request_options
        )
        return _response.data


class AsyncDeviceRedistributionCollectorSettingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDeviceRedistributionCollectorSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDeviceRedistributionCollectorSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDeviceRedistributionCollectorSettingsClient
        """
        return self._raw_client

    async def list_device_redistribution_collector_settings(
        self,
        *,
        folder: typing.Optional[str] = None,
        snippet: typing.Optional[str] = None,
        device: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[DeviceRedistributionCollector]:
        """
        Retrieve a list of device redistribution collector settings.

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
        typing.List[DeviceRedistributionCollector]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.device_redistribution_collector_settings.list_device_redistribution_collector_settings()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_device_redistribution_collector_settings(
            folder=folder, snippet=snippet, device=device, request_options=request_options
        )
        return _response.data

    async def create_device_redistribution_collector_settings(
        self, *, request: DeviceRedistributionCollector, request_options: typing.Optional[RequestOptions] = None
    ) -> DeviceRedistributionCollector:
        """
        Create new device redistribution collector settings.

        Parameters
        ----------
        request : DeviceRedistributionCollector

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeviceRedistributionCollector
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, DeviceRedistributionCollectorFolder

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.device_redistribution_collector_settings.create_device_redistribution_collector_settings(
                request=DeviceRedistributionCollectorFolder(
                    folder="My Folder",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_device_redistribution_collector_settings(
            request=request, request_options=request_options
        )
        return _response.data

    async def get_device_redistribution_collector_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeviceRedistributionCollector:
        """
        Retrieve existing device redistribution collector settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeviceRedistributionCollector
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.device_redistribution_collector_settings.get_device_redistribution_collector_settings_by_id(
                id="123e4567-e89b-12d3-a456-426655440000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_device_redistribution_collector_settings_by_id(
            id, request_options=request_options
        )
        return _response.data

    async def update_device_redistribution_collector_settings_by_id(
        self,
        id: str,
        *,
        request: DeviceRedistributionCollector,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DeviceRedistributionCollector:
        """
        Update the device redistribution collector settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request : DeviceRedistributionCollector

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeviceRedistributionCollector
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, DeviceRedistributionCollectorFolder

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.device_redistribution_collector_settings.update_device_redistribution_collector_settings_by_id(
                id="123e4567-e89b-12d3-a456-426655440000",
                request=DeviceRedistributionCollectorFolder(
                    folder="My Folder",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_device_redistribution_collector_settings_by_id(
            id, request=request, request_options=request_options
        )
        return _response.data

    async def delete_device_redistribution_collector_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete the device redistribution collector settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.device_redistribution_collector_settings.delete_device_redistribution_collector_settings_by_id(
                id="123e4567-e89b-12d3-a456-426655440000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_device_redistribution_collector_settings_by_id(
            id, request_options=request_options
        )
        return _response.data
