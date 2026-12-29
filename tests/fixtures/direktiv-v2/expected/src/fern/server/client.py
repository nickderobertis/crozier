

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawServerClient, RawServerClient
from .types.get_api_v2status_response import GetApiV2StatusResponse
from .types.post_api_v2jx_response import PostApiV2JxResponse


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

    def perform_a_jx_query(self, *, request_options: typing.Optional[RequestOptions] = None) -> PostApiV2JxResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostApiV2JxResponse
            JX helper API.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.server.perform_a_jx_query()
        """
        _response = self._raw_client.perform_a_jx_query(request_options=request_options)
        return _response.data

    def get_server_status_information(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2StatusResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2StatusResponse
            Server status information.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.server.get_server_status_information()
        """
        _response = self._raw_client.get_server_status_information(request_options=request_options)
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

    async def perform_a_jx_query(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PostApiV2JxResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostApiV2JxResponse
            JX helper API.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.server.perform_a_jx_query()


        asyncio.run(main())
        """
        _response = await self._raw_client.perform_a_jx_query(request_options=request_options)
        return _response.data

    async def get_server_status_information(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2StatusResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2StatusResponse
            Server status information.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.server.get_server_status_information()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_server_status_information(request_options=request_options)
        return _response.data
