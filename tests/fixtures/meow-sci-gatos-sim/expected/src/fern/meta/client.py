

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.status import Status
from .raw_client import AsyncRawMetaClient, RawMetaClient


class MetaClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMetaClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMetaClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMetaClient
        """
        return self._raw_client

    def get_status(self, *, request_options: typing.Optional[RequestOptions] = None) -> Status:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Status
            Status projection.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.meta.get_status()
        """
        _response = self._raw_client.get_status(request_options=request_options)
        return _response.data

    def get_open_api(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Dict[str, typing.Any]:
        """
        The running server serves its own OpenAPI 3.1 document here for codegen.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            The OpenAPI document.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.meta.get_open_api()
        """
        _response = self._raw_client.get_open_api(request_options=request_options)
        return _response.data


class AsyncMetaClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMetaClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMetaClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMetaClient
        """
        return self._raw_client

    async def get_status(self, *, request_options: typing.Optional[RequestOptions] = None) -> Status:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Status
            Status projection.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.meta.get_status()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_status(request_options=request_options)
        return _response.data

    async def get_open_api(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        The running server serves its own OpenAPI 3.1 document here for codegen.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            The OpenAPI document.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.meta.get_open_api()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_open_api(request_options=request_options)
        return _response.data
