

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.vpn_settings import VpnSettings
from .raw_client import AsyncRawVpnSettingsClient, RawVpnSettingsClient


OMIT = typing.cast(typing.Any, ...)


class VpnSettingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawVpnSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawVpnSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawVpnSettingsClient
        """
        return self._raw_client

    def list_vpn_settings(
        self,
        *,
        folder: typing.Optional[str] = None,
        snippet: typing.Optional[str] = None,
        device: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[VpnSettings]:
        """
        Retrieve a list of VPN settings.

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
        typing.List[VpnSettings]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.vpn_settings.list_vpn_settings()
        """
        _response = self._raw_client.list_vpn_settings(
            folder=folder, snippet=snippet, device=device, request_options=request_options
        )
        return _response.data

    def create_vpn_settings(
        self, *, request: VpnSettings, request_options: typing.Optional[RequestOptions] = None
    ) -> VpnSettings:
        """
        Create new VPN settings.

        Parameters
        ----------
        request : VpnSettings

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VpnSettings
            Created

        Examples
        --------
        from fern import FernApi, VpnSettingsFolder

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.vpn_settings.create_vpn_settings(
            request=VpnSettingsFolder(
                folder="My Folder",
            ),
        )
        """
        _response = self._raw_client.create_vpn_settings(request=request, request_options=request_options)
        return _response.data

    def get_vpn_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VpnSettings:
        """
        Retrieve existing VPN settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VpnSettings
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.vpn_settings.get_vpn_settings_by_id(
            id="123e4567-e89b-12d3-a456-426655440000",
        )
        """
        _response = self._raw_client.get_vpn_settings_by_id(id, request_options=request_options)
        return _response.data

    def update_vpn_settings_by_id(
        self, id: str, *, request: VpnSettings, request_options: typing.Optional[RequestOptions] = None
    ) -> VpnSettings:
        """
        Update the VPN settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request : VpnSettings

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VpnSettings
            OK

        Examples
        --------
        from fern import FernApi, VpnSettingsFolder

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.vpn_settings.update_vpn_settings_by_id(
            id="123e4567-e89b-12d3-a456-426655440000",
            request=VpnSettingsFolder(
                folder="My Folder",
            ),
        )
        """
        _response = self._raw_client.update_vpn_settings_by_id(id, request=request, request_options=request_options)
        return _response.data

    def delete_vpn_settings_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete the VPN settings.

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
        client.vpn_settings.delete_vpn_settings_by_id(
            id="123e4567-e89b-12d3-a456-426655440000",
        )
        """
        _response = self._raw_client.delete_vpn_settings_by_id(id, request_options=request_options)
        return _response.data


class AsyncVpnSettingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawVpnSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawVpnSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawVpnSettingsClient
        """
        return self._raw_client

    async def list_vpn_settings(
        self,
        *,
        folder: typing.Optional[str] = None,
        snippet: typing.Optional[str] = None,
        device: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[VpnSettings]:
        """
        Retrieve a list of VPN settings.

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
        typing.List[VpnSettings]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.vpn_settings.list_vpn_settings()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_vpn_settings(
            folder=folder, snippet=snippet, device=device, request_options=request_options
        )
        return _response.data

    async def create_vpn_settings(
        self, *, request: VpnSettings, request_options: typing.Optional[RequestOptions] = None
    ) -> VpnSettings:
        """
        Create new VPN settings.

        Parameters
        ----------
        request : VpnSettings

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VpnSettings
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, VpnSettingsFolder

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.vpn_settings.create_vpn_settings(
                request=VpnSettingsFolder(
                    folder="My Folder",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_vpn_settings(request=request, request_options=request_options)
        return _response.data

    async def get_vpn_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VpnSettings:
        """
        Retrieve existing VPN settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VpnSettings
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.vpn_settings.get_vpn_settings_by_id(
                id="123e4567-e89b-12d3-a456-426655440000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_vpn_settings_by_id(id, request_options=request_options)
        return _response.data

    async def update_vpn_settings_by_id(
        self, id: str, *, request: VpnSettings, request_options: typing.Optional[RequestOptions] = None
    ) -> VpnSettings:
        """
        Update the VPN settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request : VpnSettings

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VpnSettings
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, VpnSettingsFolder

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.vpn_settings.update_vpn_settings_by_id(
                id="123e4567-e89b-12d3-a456-426655440000",
                request=VpnSettingsFolder(
                    folder="My Folder",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_vpn_settings_by_id(
            id, request=request, request_options=request_options
        )
        return _response.data

    async def delete_vpn_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete the VPN settings.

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
            await client.vpn_settings.delete_vpn_settings_by_id(
                id="123e4567-e89b-12d3-a456-426655440000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_vpn_settings_by_id(id, request_options=request_options)
        return _response.data
