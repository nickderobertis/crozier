

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.response_token import ResponseToken
from .raw_client import AsyncRawAuthRefreshAccessTokenClient, RawAuthRefreshAccessTokenClient


OMIT = typing.cast(typing.Any, ...)


class AuthRefreshAccessTokenClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAuthRefreshAccessTokenClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAuthRefreshAccessTokenClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAuthRefreshAccessTokenClient
        """
        return self._raw_client

    def auth_user_refresh_token(
        self, *, account_id: typing.Optional[int] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> ResponseToken:
        """
        Refresh JWT access token, via a POST request.

        Parameters
        ----------
        account_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseToken


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authorization="YOUR_AUTHORIZATION",
            token="YOUR_TOKEN",
        )
        client.auth_refresh_access_token.auth_user_refresh_token(
            account_id=0,
        )
        """
        _response = self._raw_client.auth_user_refresh_token(account_id=account_id, request_options=request_options)
        return _response.data


class AsyncAuthRefreshAccessTokenClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAuthRefreshAccessTokenClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAuthRefreshAccessTokenClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAuthRefreshAccessTokenClient
        """
        return self._raw_client

    async def auth_user_refresh_token(
        self, *, account_id: typing.Optional[int] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> ResponseToken:
        """
        Refresh JWT access token, via a POST request.

        Parameters
        ----------
        account_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseToken


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authorization="YOUR_AUTHORIZATION",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.auth_refresh_access_token.auth_user_refresh_token(
                account_id=0,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.auth_user_refresh_token(
            account_id=account_id, request_options=request_options
        )
        return _response.data
