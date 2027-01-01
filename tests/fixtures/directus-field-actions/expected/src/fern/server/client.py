

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawServerClient, RawServerClient
from .types.server_info_response import ServerInfoResponse


class ServerClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawServerClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawServerClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawServerClient
        """
        return self._raw_client

    def info(
        self, *, super_admin_token: int, request_options: typing.Optional[RequestOptions] = None
    ) -> ServerInfoResponse:
        """
        Perform a system status check and return the options.

        Parameters
        ----------
        super_admin_token : int
            The first time you create a project, the provided token will be saved and required for subsequent project installs. It can also be found and configured in `/config/__api.json` on your server.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerInfoResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.server.info(
            super_admin_token=1,
        )
        """
        _response = self._raw_client.info(super_admin_token=super_admin_token, request_options=request_options)
        return _response.data

    def ping(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Ping, pong. Ping.. pong.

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
        client.server.ping()
        """
        _response = self._raw_client.ping(request_options=request_options)
        return _response.data


class AsyncServerClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawServerClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawServerClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawServerClient
        """
        return self._raw_client

    async def info(
        self, *, super_admin_token: int, request_options: typing.Optional[RequestOptions] = None
    ) -> ServerInfoResponse:
        """
        Perform a system status check and return the options.

        Parameters
        ----------
        super_admin_token : int
            The first time you create a project, the provided token will be saved and required for subsequent project installs. It can also be found and configured in `/config/__api.json` on your server.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerInfoResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.server.info(
                super_admin_token=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.info(super_admin_token=super_admin_token, request_options=request_options)
        return _response.data

    async def ping(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Ping, pong. Ping.. pong.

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
            await client.server.ping()


        asyncio.run(main())
        """
        _response = await self._raw_client.ping(request_options=request_options)
        return _response.data
