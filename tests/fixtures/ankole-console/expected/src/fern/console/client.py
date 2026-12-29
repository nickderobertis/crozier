

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.console_readiness_response import ConsoleReadinessResponse
from .raw_client import AsyncRawConsoleClient, RawConsoleClient


class ConsoleClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawConsoleClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawConsoleClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawConsoleClient
        """
        return self._raw_client

    def ankole_web_console_readiness_controller_show(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ConsoleReadinessResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConsoleReadinessResponse
            Console readiness

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.console.ankole_web_console_readiness_controller_show()
        """
        _response = self._raw_client.ankole_web_console_readiness_controller_show(request_options=request_options)
        return _response.data


class AsyncConsoleClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawConsoleClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawConsoleClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawConsoleClient
        """
        return self._raw_client

    async def ankole_web_console_readiness_controller_show(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ConsoleReadinessResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConsoleReadinessResponse
            Console readiness

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.console.ankole_web_console_readiness_controller_show()


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_console_readiness_controller_show(request_options=request_options)
        return _response.data
