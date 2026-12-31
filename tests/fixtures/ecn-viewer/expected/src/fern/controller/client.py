

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.io_fog_types_response import IoFogTypesResponse
from ..types.service_status_response import ServiceStatusResponse
from .raw_client import AsyncRawControllerClient, RawControllerClient


class ControllerClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawControllerClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawControllerClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawControllerClient
        """
        return self._raw_client

    def get_service_status(self, *, request_options: typing.Optional[RequestOptions] = None) -> ServiceStatusResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServiceStatusResponse
            Service status

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.controller.get_service_status()
        """
        _response = self._raw_client.get_service_status(request_options=request_options)
        return _response.data

    def get_io_fog_types(self, *, request_options: typing.Optional[RequestOptions] = None) -> IoFogTypesResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IoFogTypesResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.controller.get_io_fog_types()
        """
        _response = self._raw_client.get_io_fog_types(request_options=request_options)
        return _response.data


class AsyncControllerClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawControllerClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawControllerClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawControllerClient
        """
        return self._raw_client

    async def get_service_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ServiceStatusResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServiceStatusResponse
            Service status

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.controller.get_service_status()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_service_status(request_options=request_options)
        return _response.data

    async def get_io_fog_types(self, *, request_options: typing.Optional[RequestOptions] = None) -> IoFogTypesResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IoFogTypesResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.controller.get_io_fog_types()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_io_fog_types(request_options=request_options)
        return _response.data
