

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.info_response import InfoResponse
from .raw_client import AsyncRawConnectorInfoClient, RawConnectorInfoClient


class ConnectorInfoClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawConnectorInfoClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawConnectorInfoClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawConnectorInfoClient
        """
        return self._raw_client

    def list_supported_functions(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[InfoResponse]:
        """
        Returns map of functional code and implemented end points

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[InfoResponse]
            Functions found

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.connector_info.list_supported_functions()
        """
        _response = self._raw_client.list_supported_functions(request_options=request_options)
        return _response.data


class AsyncConnectorInfoClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawConnectorInfoClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawConnectorInfoClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawConnectorInfoClient
        """
        return self._raw_client

    async def list_supported_functions(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[InfoResponse]:
        """
        Returns map of functional code and implemented end points

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[InfoResponse]
            Functions found

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.connector_info.list_supported_functions()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_supported_functions(request_options=request_options)
        return _response.data
