

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.status import Status
from ..types.status_list_response import StatusListResponse
from .raw_client import AsyncRawStatusClient, RawStatusClient


class StatusClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawStatusClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawStatusClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawStatusClient
        """
        return self._raw_client

    def list_installations(self, *, request_options: typing.Optional[RequestOptions] = None) -> StatusListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusListResponse
            List of installations with status

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.status.list_installations()
        """
        _response = self._raw_client.list_installations(request_options=request_options)
        return _response.data

    def get_installation_status(self, name: str, *, request_options: typing.Optional[RequestOptions] = None) -> Status:
        """
        Parameters
        ----------
        name : str
            Installation name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Status
            Installation status

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.status.get_installation_status(
            name="name",
        )
        """
        _response = self._raw_client.get_installation_status(name, request_options=request_options)
        return _response.data


class AsyncStatusClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawStatusClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawStatusClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawStatusClient
        """
        return self._raw_client

    async def list_installations(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StatusListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusListResponse
            List of installations with status

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.status.list_installations()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_installations(request_options=request_options)
        return _response.data

    async def get_installation_status(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Status:
        """
        Parameters
        ----------
        name : str
            Installation name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Status
            Installation status

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.status.get_installation_status(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_installation_status(name, request_options=request_options)
        return _response.data
