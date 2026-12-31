

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.io_fog_node_tunnel_status_info_response import IoFogNodeTunnelStatusInfoResponse
from .raw_client import AsyncRawTunnelClient, RawTunnelClient
from .types.action_body_action import ActionBodyAction


OMIT = typing.cast(typing.Any, ...)


class TunnelClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTunnelClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTunnelClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTunnelClient
        """
        return self._raw_client

    def get_io_fog_node_ssh_tunnel_status_info(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> IoFogNodeTunnelStatusInfoResponse:
        """
        Parameters
        ----------
        uuid_ : str
            ioFog node id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IoFogNodeTunnelStatusInfoResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.tunnel.get_io_fog_node_ssh_tunnel_status_info(
            uuid_="uuid",
        )
        """
        _response = self._raw_client.get_io_fog_node_ssh_tunnel_status_info(uuid_, request_options=request_options)
        return _response.data

    def open_io_fog_node_ssh_tunnel(
        self,
        uuid_: str,
        *,
        action: typing.Optional[ActionBodyAction] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            ioFog node id

        action : typing.Optional[ActionBodyAction]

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
        client.tunnel.open_io_fog_node_ssh_tunnel(
            uuid_="uuid",
        )
        """
        _response = self._raw_client.open_io_fog_node_ssh_tunnel(uuid_, action=action, request_options=request_options)
        return _response.data


class AsyncTunnelClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTunnelClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTunnelClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTunnelClient
        """
        return self._raw_client

    async def get_io_fog_node_ssh_tunnel_status_info(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> IoFogNodeTunnelStatusInfoResponse:
        """
        Parameters
        ----------
        uuid_ : str
            ioFog node id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IoFogNodeTunnelStatusInfoResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tunnel.get_io_fog_node_ssh_tunnel_status_info(
                uuid_="uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_io_fog_node_ssh_tunnel_status_info(
            uuid_, request_options=request_options
        )
        return _response.data

    async def open_io_fog_node_ssh_tunnel(
        self,
        uuid_: str,
        *,
        action: typing.Optional[ActionBodyAction] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            ioFog node id

        action : typing.Optional[ActionBodyAction]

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
            await client.tunnel.open_io_fog_node_ssh_tunnel(
                uuid_="uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.open_io_fog_node_ssh_tunnel(
            uuid_, action=action, request_options=request_options
        )
        return _response.data
