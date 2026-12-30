

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.token_response import TokenResponse
from .raw_client import AsyncRawAuthenticationClient, RawAuthenticationClient
from .types.create_token_request_grant_type import CreateTokenRequestGrantType


OMIT = typing.cast(typing.Any, ...)


class AuthenticationClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAuthenticationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAuthenticationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAuthenticationClient
        """
        return self._raw_client

    def create_token(
        self,
        *,
        grant_type: CreateTokenRequestGrantType,
        client_id: str,
        client_secret: str,
        code: typing.Optional[str] = OMIT,
        refresh_token: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TokenResponse:
        """
        Exchange client credentials for a time-limited access token.
        Tokens expire after 3600 seconds (1 hour).

        Parameters
        ----------
        grant_type : CreateTokenRequestGrantType
            OAuth 2.0 grant type

        client_id : str
            Your application's client ID

        client_secret : str
            Your application's client secret

        code : typing.Optional[str]
            Authorization code (required for `authorization_code` grant)

        refresh_token : typing.Optional[str]
            Refresh token (required for `refresh_token` grant)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TokenResponse
            Token generated successfully

        Examples
        --------
        from fern.authentication import CreateTokenRequestGrantType

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.authentication.create_token(
            grant_type=CreateTokenRequestGrantType.CLIENT_CREDENTIALS,
            client_id="vp_live_ck_9f8a7b6c5d4e3f2a",
            client_secret="vp_live_sk_1a2b3c4d5e6f7g8h",
        )
        """
        _response = self._raw_client.create_token(
            grant_type=grant_type,
            client_id=client_id,
            client_secret=client_secret,
            code=code,
            refresh_token=refresh_token,
            request_options=request_options,
        )
        return _response.data


class AsyncAuthenticationClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAuthenticationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAuthenticationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAuthenticationClient
        """
        return self._raw_client

    async def create_token(
        self,
        *,
        grant_type: CreateTokenRequestGrantType,
        client_id: str,
        client_secret: str,
        code: typing.Optional[str] = OMIT,
        refresh_token: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TokenResponse:
        """
        Exchange client credentials for a time-limited access token.
        Tokens expire after 3600 seconds (1 hour).

        Parameters
        ----------
        grant_type : CreateTokenRequestGrantType
            OAuth 2.0 grant type

        client_id : str
            Your application's client ID

        client_secret : str
            Your application's client secret

        code : typing.Optional[str]
            Authorization code (required for `authorization_code` grant)

        refresh_token : typing.Optional[str]
            Refresh token (required for `refresh_token` grant)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TokenResponse
            Token generated successfully

        Examples
        --------
        import asyncio

        from fern.authentication import CreateTokenRequestGrantType

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.authentication.create_token(
                grant_type=CreateTokenRequestGrantType.CLIENT_CREDENTIALS,
                client_id="vp_live_ck_9f8a7b6c5d4e3f2a",
                client_secret="vp_live_sk_1a2b3c4d5e6f7g8h",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_token(
            grant_type=grant_type,
            client_id=client_id,
            client_secret=client_secret,
            code=code,
            refresh_token=refresh_token,
            request_options=request_options,
        )
        return _response.data
