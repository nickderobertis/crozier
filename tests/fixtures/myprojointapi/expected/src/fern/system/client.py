

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawSystemClient, RawSystemClient
from .types.thirty_six_fe1d1c49bda8f10c9de9bfabd73c7e_response import ThirtySixFe1D1C49Bda8F10C9De9Bfabd73C7EResponse


OMIT = typing.cast(typing.Any, ...)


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

    def _36fe1d1c49bda8f10c9de9bfabd73c7e(
        self, *, platform: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> ThirtySixFe1D1C49Bda8F10C9De9Bfabd73C7EResponse:
        """
        Parameters
        ----------
        platform : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ThirtySixFe1D1C49Bda8F10C9De9Bfabd73C7EResponse
            Configuration retrieved successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.system._36fe1d1c49bda8f10c9de9bfabd73c7e()
        """
        _response = self._raw_client._36fe1d1c49bda8f10c9de9bfabd73c7e(
            platform=platform, request_options=request_options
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

    async def _36fe1d1c49bda8f10c9de9bfabd73c7e(
        self, *, platform: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> ThirtySixFe1D1C49Bda8F10C9De9Bfabd73C7EResponse:
        """
        Parameters
        ----------
        platform : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ThirtySixFe1D1C49Bda8F10C9De9Bfabd73C7EResponse
            Configuration retrieved successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.system._36fe1d1c49bda8f10c9de9bfabd73c7e()


        asyncio.run(main())
        """
        _response = await self._raw_client._36fe1d1c49bda8f10c9de9bfabd73c7e(
            platform=platform, request_options=request_options
        )
        return _response.data
