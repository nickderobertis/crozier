

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawAuthinfoClient, RawAuthinfoClient
from .types.get_authinfo_response import GetAuthinfoResponse


class AuthinfoClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAuthinfoClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAuthinfoClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAuthinfoClient
        """
        return self._raw_client

    def get_authinfo(self, *, request_options: typing.Optional[RequestOptions] = None) -> GetAuthinfoResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAuthinfoResponse
            A JSON object containing the authentication information

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.authinfo.get_authinfo()
        """
        _response = self._raw_client.get_authinfo(request_options=request_options)
        return _response.data


class AsyncAuthinfoClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAuthinfoClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAuthinfoClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAuthinfoClient
        """
        return self._raw_client

    async def get_authinfo(self, *, request_options: typing.Optional[RequestOptions] = None) -> GetAuthinfoResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAuthinfoResponse
            A JSON object containing the authentication information

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.authinfo.get_authinfo()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_authinfo(request_options=request_options)
        return _response.data
