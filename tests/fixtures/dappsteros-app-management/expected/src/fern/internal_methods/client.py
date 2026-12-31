

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawInternalMethodsClient, RawInternalMethodsClient
from .types.get_app_grid_response import GetAppGridResponse


class InternalMethodsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawInternalMethodsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawInternalMethodsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawInternalMethodsClient
        """
        return self._raw_client

    def get_app_grid(self, *, request_options: typing.Optional[RequestOptions] = None) -> GetAppGridResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAppGridResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.internal_methods.get_app_grid()
        """
        _response = self._raw_client.get_app_grid(request_options=request_options)
        return _response.data


class AsyncInternalMethodsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawInternalMethodsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawInternalMethodsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawInternalMethodsClient
        """
        return self._raw_client

    async def get_app_grid(self, *, request_options: typing.Optional[RequestOptions] = None) -> GetAppGridResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAppGridResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.internal_methods.get_app_grid()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_app_grid(request_options=request_options)
        return _response.data
