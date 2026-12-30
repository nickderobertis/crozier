

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawSystemClient, RawSystemClient
from .types.get_api_v2system_runtime_info_response import GetApiV2SystemRuntimeInfoResponse


class SystemClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSystemClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSystemClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSystemClient
        """
        return self._raw_client

    def information_about_the_underlying_host_valetudo_is_running_on(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2SystemRuntimeInfoResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2SystemRuntimeInfoResponse
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.system.information_about_the_underlying_host_valetudo_is_running_on()
        """
        _response = self._raw_client.information_about_the_underlying_host_valetudo_is_running_on(
            request_options=request_options
        )
        return _response.data


class AsyncSystemClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSystemClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSystemClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSystemClient
        """
        return self._raw_client

    async def information_about_the_underlying_host_valetudo_is_running_on(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2SystemRuntimeInfoResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2SystemRuntimeInfoResponse
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.system.information_about_the_underlying_host_valetudo_is_running_on()


        asyncio.run(main())
        """
        _response = await self._raw_client.information_about_the_underlying_host_valetudo_is_running_on(
            request_options=request_options
        )
        return _response.data
