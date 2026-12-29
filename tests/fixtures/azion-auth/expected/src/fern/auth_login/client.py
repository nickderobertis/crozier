

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.response_login import ResponseLogin
from ..types.user_login_method_response import UserLoginMethodResponse
from .raw_client import AsyncRawAuthLoginClient, RawAuthLoginClient


OMIT = typing.cast(typing.Any, ...)


class AuthLoginClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAuthLoginClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAuthLoginClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAuthLoginClient
        """
        return self._raw_client

    def auth_user_login(
        self,
        *,
        email: str,
        password: str,
        account_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseLogin:
        """
        This endpoint performs user authentication and issues the user’s JWT tokens.The response depends on whether multi-factor authentication (MFA) is enabled for the user:
         - If the user does not have MFA enabled, the API returns a TokenPair object containing the access_token and refresh_token, allowing immediate authentication.
         - If the user has MFA enabled, the response returns an MFAToken object.This temporary token must be used in the MFA verification endpoint to complete authentication.After successful verification of the second factor, the TokenPair is issued.

        Parameters
        ----------
        email : str

        password : str
            User password

        account_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseLogin


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authorization="YOUR_AUTHORIZATION",
            token="YOUR_TOKEN",
        )
        client.auth_login.auth_user_login(
            email="email",
            password="password",
            account_id=0,
        )
        """
        _response = self._raw_client.auth_user_login(
            email=email, password=password, account_id=account_id, request_options=request_options
        )
        return _response.data

    def auth_user_login_method(
        self,
        *,
        email: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UserLoginMethodResponse:
        """
        Returns the login type configured for the user. This indicates whether the user authenticates directly via Azion credentials (login) or via a federated Identity Provider (federated) linked to their account.
        This endpoint allows clients to determine whether to proceed with Azion's native login flow or redirect the user to the Identity Provider (IdP) for authentication.

        Parameters
        ----------
        email : typing.Optional[str]
            Email address of the user

        fields : typing.Optional[str]
            Comma-separated list of field names to include in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserLoginMethodResponse


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authorization="YOUR_AUTHORIZATION",
            token="YOUR_TOKEN",
        )
        client.auth_login.auth_user_login_method()
        """
        _response = self._raw_client.auth_user_login_method(email=email, fields=fields, request_options=request_options)
        return _response.data


class AsyncAuthLoginClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAuthLoginClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAuthLoginClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAuthLoginClient
        """
        return self._raw_client

    async def auth_user_login(
        self,
        *,
        email: str,
        password: str,
        account_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseLogin:
        """
        This endpoint performs user authentication and issues the user’s JWT tokens.The response depends on whether multi-factor authentication (MFA) is enabled for the user:
         - If the user does not have MFA enabled, the API returns a TokenPair object containing the access_token and refresh_token, allowing immediate authentication.
         - If the user has MFA enabled, the response returns an MFAToken object.This temporary token must be used in the MFA verification endpoint to complete authentication.After successful verification of the second factor, the TokenPair is issued.

        Parameters
        ----------
        email : str

        password : str
            User password

        account_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseLogin


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authorization="YOUR_AUTHORIZATION",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.auth_login.auth_user_login(
                email="email",
                password="password",
                account_id=0,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.auth_user_login(
            email=email, password=password, account_id=account_id, request_options=request_options
        )
        return _response.data

    async def auth_user_login_method(
        self,
        *,
        email: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UserLoginMethodResponse:
        """
        Returns the login type configured for the user. This indicates whether the user authenticates directly via Azion credentials (login) or via a federated Identity Provider (federated) linked to their account.
        This endpoint allows clients to determine whether to proceed with Azion's native login flow or redirect the user to the Identity Provider (IdP) for authentication.

        Parameters
        ----------
        email : typing.Optional[str]
            Email address of the user

        fields : typing.Optional[str]
            Comma-separated list of field names to include in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserLoginMethodResponse


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authorization="YOUR_AUTHORIZATION",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.auth_login.auth_user_login_method()


        asyncio.run(main())
        """
        _response = await self._raw_client.auth_user_login_method(
            email=email, fields=fields, request_options=request_options
        )
        return _response.data
