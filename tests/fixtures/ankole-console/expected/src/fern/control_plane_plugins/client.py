

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.control_plane_plugin_list_response import ControlPlanePluginListResponse
from .raw_client import AsyncRawControlPlanePluginsClient, RawControlPlanePluginsClient


OMIT = typing.cast(typing.Any, ...)


class ControlPlanePluginsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawControlPlanePluginsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawControlPlanePluginsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawControlPlanePluginsClient
        """
        return self._raw_client

    def ankole_web_control_plane_plugin_controller_index(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ControlPlanePluginListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ControlPlanePluginListResponse
            Control Plane Plugins

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.control_plane_plugins.ankole_web_control_plane_plugin_controller_index()
        """
        _response = self._raw_client.ankole_web_control_plane_plugin_controller_index(request_options=request_options)
        return _response.data

    def ankole_web_control_plane_plugin_controller_update(
        self, *, enabled: bool, id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ControlPlanePluginListResponse:
        """
        Parameters
        ----------
        enabled : bool

        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ControlPlanePluginListResponse
            Control Plane Plugins

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.control_plane_plugins.ankole_web_control_plane_plugin_controller_update(
            enabled=True,
            id="id",
        )
        """
        _response = self._raw_client.ankole_web_control_plane_plugin_controller_update(
            enabled=enabled, id=id, request_options=request_options
        )
        return _response.data


class AsyncControlPlanePluginsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawControlPlanePluginsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawControlPlanePluginsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawControlPlanePluginsClient
        """
        return self._raw_client

    async def ankole_web_control_plane_plugin_controller_index(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ControlPlanePluginListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ControlPlanePluginListResponse
            Control Plane Plugins

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.control_plane_plugins.ankole_web_control_plane_plugin_controller_index()


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_control_plane_plugin_controller_index(
            request_options=request_options
        )
        return _response.data

    async def ankole_web_control_plane_plugin_controller_update(
        self, *, enabled: bool, id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ControlPlanePluginListResponse:
        """
        Parameters
        ----------
        enabled : bool

        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ControlPlanePluginListResponse
            Control Plane Plugins

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.control_plane_plugins.ankole_web_control_plane_plugin_controller_update(
                enabled=True,
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_control_plane_plugin_controller_update(
            enabled=enabled, id=id, request_options=request_options
        )
        return _response.data
