

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.api_response_string import ApiResponseString
from .raw_client import AsyncRawOAuthApiClient, RawOAuthApiClient


class OAuthApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawOAuthApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawOAuthApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawOAuthApiClient
        """
        return self._raw_client

    def logout(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.o_auth_api.logout()
        """
        _response = self._raw_client.logout(request_options=request_options)
        return _response.data

    def logout1(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.o_auth_api.logout1()
        """
        _response = self._raw_client.logout1(request_options=request_options)
        return _response.data

    def get_access_token(self, *, request_options: typing.Optional[RequestOptions] = None) -> ApiResponseString:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseString
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.o_auth_api.get_access_token()
        """
        _response = self._raw_client.get_access_token(request_options=request_options)
        return _response.data

    def get_auth_server_name(self, *, request_options: typing.Optional[RequestOptions] = None) -> ApiResponseString:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseString
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.o_auth_api.get_auth_server_name()
        """
        _response = self._raw_client.get_auth_server_name(request_options=request_options)
        return _response.data

    def handle_auth_request(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.o_auth_api.handle_auth_request()
        """
        _response = self._raw_client.handle_auth_request(request_options=request_options)
        return _response.data


class AsyncOAuthApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawOAuthApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawOAuthApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawOAuthApiClient
        """
        return self._raw_client

    async def logout(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.o_auth_api.logout()


        asyncio.run(main())
        """
        _response = await self._raw_client.logout(request_options=request_options)
        return _response.data

    async def logout1(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.o_auth_api.logout1()


        asyncio.run(main())
        """
        _response = await self._raw_client.logout1(request_options=request_options)
        return _response.data

    async def get_access_token(self, *, request_options: typing.Optional[RequestOptions] = None) -> ApiResponseString:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseString
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.o_auth_api.get_access_token()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_access_token(request_options=request_options)
        return _response.data

    async def get_auth_server_name(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseString:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseString
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.o_auth_api.get_auth_server_name()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_auth_server_name(request_options=request_options)
        return _response.data

    async def handle_auth_request(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.o_auth_api.handle_auth_request()


        asyncio.run(main())
        """
        _response = await self._raw_client.handle_auth_request(request_options=request_options)
        return _response.data
