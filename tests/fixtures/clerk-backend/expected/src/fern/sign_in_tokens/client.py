

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.sign_in_token import SignInToken
from .raw_client import AsyncRawSignInTokensClient, RawSignInTokensClient


OMIT = typing.cast(typing.Any, ...)


class SignInTokensClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSignInTokensClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSignInTokensClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSignInTokensClient
        """
        return self._raw_client

    def signin_tokens_create_token(
        self,
        *,
        user_id: typing.Optional[str] = OMIT,
        expires_in_seconds: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SignInToken:
        """
        Creates a new sign-in token and associates it with the given user.
        By default, sign-in tokens expire in 30 days.
        You can optionally supply a different duration in seconds using the `expires_in_seconds` property.

        Parameters
        ----------
        user_id : typing.Optional[str]
            The ID of the user that can use the newly created sign in token

        expires_in_seconds : typing.Optional[int]
            Optional parameter to specify the life duration of the sign in token in seconds.
            By default, the duration is 30 days.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SignInToken
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.sign_in_tokens.signin_tokens_create_token()
        """
        _response = self._raw_client.signin_tokens_create_token(
            user_id=user_id, expires_in_seconds=expires_in_seconds, request_options=request_options
        )
        return _response.data

    def signin_tokens_revoke_token(
        self, sign_in_token_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SignInToken:
        """
        Revokes a pending sign-in token

        Parameters
        ----------
        sign_in_token_id : str
            The ID of the sign-in token to be revoked

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SignInToken
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.sign_in_tokens.signin_tokens_revoke_token(
            sign_in_token_id="sign_in_token_id",
        )
        """
        _response = self._raw_client.signin_tokens_revoke_token(sign_in_token_id, request_options=request_options)
        return _response.data


class AsyncSignInTokensClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSignInTokensClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSignInTokensClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSignInTokensClient
        """
        return self._raw_client

    async def signin_tokens_create_token(
        self,
        *,
        user_id: typing.Optional[str] = OMIT,
        expires_in_seconds: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SignInToken:
        """
        Creates a new sign-in token and associates it with the given user.
        By default, sign-in tokens expire in 30 days.
        You can optionally supply a different duration in seconds using the `expires_in_seconds` property.

        Parameters
        ----------
        user_id : typing.Optional[str]
            The ID of the user that can use the newly created sign in token

        expires_in_seconds : typing.Optional[int]
            Optional parameter to specify the life duration of the sign in token in seconds.
            By default, the duration is 30 days.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SignInToken
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.sign_in_tokens.signin_tokens_create_token()


        asyncio.run(main())
        """
        _response = await self._raw_client.signin_tokens_create_token(
            user_id=user_id, expires_in_seconds=expires_in_seconds, request_options=request_options
        )
        return _response.data

    async def signin_tokens_revoke_token(
        self, sign_in_token_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SignInToken:
        """
        Revokes a pending sign-in token

        Parameters
        ----------
        sign_in_token_id : str
            The ID of the sign-in token to be revoked

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SignInToken
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.sign_in_tokens.signin_tokens_revoke_token(
                sign_in_token_id="sign_in_token_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.signin_tokens_revoke_token(sign_in_token_id, request_options=request_options)
        return _response.data
