

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.api_response_auth_success_response import ApiResponseAuthSuccessResponse
from ..types.api_response_message_response import ApiResponseMessageResponse
from .raw_client import AsyncRawAuthClient, RawAuthClient


OMIT = typing.cast(typing.Any, ...)


class AuthClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAuthClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAuthClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAuthClient
        """
        return self._raw_client

    def admin_login(
        self, *, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseAuthSuccessResponse:
        """
        Parameters
        ----------
        password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseAuthSuccessResponse
            Login successful

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.auth.admin_login(
            password="password",
        )
        """
        _response = self._raw_client.admin_login(password=password, request_options=request_options)
        return _response.data

    def admin_logout(self, *, request_options: typing.Optional[RequestOptions] = None) -> ApiResponseMessageResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseMessageResponse
            Logout successful

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.auth.admin_logout()
        """
        _response = self._raw_client.admin_logout(request_options=request_options)
        return _response.data

    def refresh_admin_token(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseAuthSuccessResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseAuthSuccessResponse
            Token refreshed

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.auth.refresh_admin_token()
        """
        _response = self._raw_client.refresh_admin_token(request_options=request_options)
        return _response.data

    def verify_admin_token(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseMessageResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseMessageResponse
            Token is valid

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.auth.verify_admin_token()
        """
        _response = self._raw_client.verify_admin_token(request_options=request_options)
        return _response.data


class AsyncAuthClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAuthClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAuthClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAuthClient
        """
        return self._raw_client

    async def admin_login(
        self, *, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseAuthSuccessResponse:
        """
        Parameters
        ----------
        password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseAuthSuccessResponse
            Login successful

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.auth.admin_login(
                password="password",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.admin_login(password=password, request_options=request_options)
        return _response.data

    async def admin_logout(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseMessageResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseMessageResponse
            Logout successful

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.auth.admin_logout()


        asyncio.run(main())
        """
        _response = await self._raw_client.admin_logout(request_options=request_options)
        return _response.data

    async def refresh_admin_token(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseAuthSuccessResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseAuthSuccessResponse
            Token refreshed

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.auth.refresh_admin_token()


        asyncio.run(main())
        """
        _response = await self._raw_client.refresh_admin_token(request_options=request_options)
        return _response.data

    async def verify_admin_token(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseMessageResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseMessageResponse
            Token is valid

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.auth.verify_admin_token()


        asyncio.run(main())
        """
        _response = await self._raw_client.verify_admin_token(request_options=request_options)
        return _response.data
