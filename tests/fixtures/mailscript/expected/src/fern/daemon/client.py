

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawDaemonClient, RawDaemonClient
from .types.get_daemon_token_response import GetDaemonTokenResponse


class DaemonClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDaemonClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDaemonClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDaemonClient
        """
        return self._raw_client

    def get_daemon_token(
        self, daemon: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetDaemonTokenResponse:
        """
        Parameters
        ----------
        daemon : str
            name of Daemon

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetDaemonTokenResponse
            Successful get operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.daemon.get_daemon_token(
            daemon="daemon",
        )
        """
        _response = self._raw_client.get_daemon_token(daemon, request_options=request_options)
        return _response.data


class AsyncDaemonClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDaemonClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDaemonClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDaemonClient
        """
        return self._raw_client

    async def get_daemon_token(
        self, daemon: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetDaemonTokenResponse:
        """
        Parameters
        ----------
        daemon : str
            name of Daemon

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetDaemonTokenResponse
            Successful get operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.daemon.get_daemon_token(
                daemon="daemon",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_daemon_token(daemon, request_options=request_options)
        return _response.data
