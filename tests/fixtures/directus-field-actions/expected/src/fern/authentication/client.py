

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawAuthenticationClient, RawAuthenticationClient
from .types.login_request_mode import LoginRequestMode
from .types.login_response import LoginResponse
from .types.logout_request_mode import LogoutRequestMode
from .types.oauth_provider_response import OauthProviderResponse
from .types.oauth_response import OauthResponse
from .types.refresh_request_mode import RefreshRequestMode
from .types.refresh_response import RefreshResponse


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

    def login(
        self,
        *,
        email: str,
        password: str,
        mode: typing.Optional[LoginRequestMode] = OMIT,
        otp: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LoginResponse:
        """
        Retrieve a Temporary Access Token

        Parameters
        ----------
        email : str
            Email address of the user you're retrieving the access token for.

        password : str
            Password of the user.

        mode : typing.Optional[LoginRequestMode]
            Whether to retrieve the refresh token in the JSON response, or in a httpOnly cookie.

        otp : typing.Optional[str]
            The user's one-time-password (if MFA is enabled).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LoginResponse
            Successful authentification

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.authentication.login(
            email="admin@example.com",
            password="password",
        )
        """
        _response = self._raw_client.login(
            email=email, password=password, mode=mode, otp=otp, request_options=request_options
        )
        return _response.data

    def refresh(
        self,
        *,
        refresh_token: typing.Optional[str] = OMIT,
        mode: typing.Optional[RefreshRequestMode] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RefreshResponse:
        """
        Refresh a Temporary Access Token.

        Parameters
        ----------
        refresh_token : typing.Optional[str]
            JWT access token you want to refresh. This token can't be expired.

        mode : typing.Optional[RefreshRequestMode]
            Whether to submit and retrieve the refresh token in the JSON response, or in a httpOnly cookie.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RefreshResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.authentication.refresh()
        """
        _response = self._raw_client.refresh(refresh_token=refresh_token, mode=mode, request_options=request_options)
        return _response.data

    def logout(
        self,
        *,
        refresh_token: typing.Optional[str] = OMIT,
        mode: typing.Optional[LogoutRequestMode] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Log Out

        Parameters
        ----------
        refresh_token : typing.Optional[str]
            The refresh token to invalidate. If you have the refresh token in a cookie through /auth/login, you don't have to submit it here.

        mode : typing.Optional[LogoutRequestMode]
            Whether the refresh token is submitted in the JSON response, or in a httpOnly cookie.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.authentication.logout()
        """
        _response = self._raw_client.logout(refresh_token=refresh_token, mode=mode, request_options=request_options)
        return _response.data

    def password_request(self, *, email: str, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Request a reset password email to be send.

        Parameters
        ----------
        email : str
            Email address of the user you're requesting a reset for.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.authentication.password_request(
            email="admin@example.com",
        )
        """
        _response = self._raw_client.password_request(email=email, request_options=request_options)
        return _response.data

    def password_reset(
        self, *, token: str, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        The request a password reset endpoint sends an email with a link to the admin app which in turn uses this endpoint to allow the user to reset their password.

        Parameters
        ----------
        token : str
            One-time use JWT token that is used to verify the user.

        password : str
            New password for the user.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.authentication.password_reset(
            token="eyJ0eXAiOiJKV1Qi...",
            password="password",
        )
        """
        _response = self._raw_client.password_reset(token=token, password=password, request_options=request_options)
        return _response.data

    def oauth(self, *, request_options: typing.Optional[RequestOptions] = None) -> OauthResponse:
        """
        List configured OAuth providers.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OauthResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.authentication.oauth()
        """
        _response = self._raw_client.oauth(request_options=request_options)
        return _response.data

    def oauth_provider(
        self,
        provider: str,
        *,
        redirect: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OauthProviderResponse:
        """
        Start OAuth flow using the specified provider

        Parameters
        ----------
        provider : str
            Key of the activated OAuth provider.

        redirect : typing.Optional[str]
            Where to redirect on successful login.<br/>If set the authentication details are set inside cookies otherwise a JSON is returned.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OauthProviderResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.authentication.oauth_provider(
            provider="provider",
        )
        """
        _response = self._raw_client.oauth_provider(provider, redirect=redirect, request_options=request_options)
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

    async def login(
        self,
        *,
        email: str,
        password: str,
        mode: typing.Optional[LoginRequestMode] = OMIT,
        otp: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LoginResponse:
        """
        Retrieve a Temporary Access Token

        Parameters
        ----------
        email : str
            Email address of the user you're retrieving the access token for.

        password : str
            Password of the user.

        mode : typing.Optional[LoginRequestMode]
            Whether to retrieve the refresh token in the JSON response, or in a httpOnly cookie.

        otp : typing.Optional[str]
            The user's one-time-password (if MFA is enabled).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LoginResponse
            Successful authentification

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.authentication.login(
                email="admin@example.com",
                password="password",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.login(
            email=email, password=password, mode=mode, otp=otp, request_options=request_options
        )
        return _response.data

    async def refresh(
        self,
        *,
        refresh_token: typing.Optional[str] = OMIT,
        mode: typing.Optional[RefreshRequestMode] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RefreshResponse:
        """
        Refresh a Temporary Access Token.

        Parameters
        ----------
        refresh_token : typing.Optional[str]
            JWT access token you want to refresh. This token can't be expired.

        mode : typing.Optional[RefreshRequestMode]
            Whether to submit and retrieve the refresh token in the JSON response, or in a httpOnly cookie.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RefreshResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.authentication.refresh()


        asyncio.run(main())
        """
        _response = await self._raw_client.refresh(
            refresh_token=refresh_token, mode=mode, request_options=request_options
        )
        return _response.data

    async def logout(
        self,
        *,
        refresh_token: typing.Optional[str] = OMIT,
        mode: typing.Optional[LogoutRequestMode] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Log Out

        Parameters
        ----------
        refresh_token : typing.Optional[str]
            The refresh token to invalidate. If you have the refresh token in a cookie through /auth/login, you don't have to submit it here.

        mode : typing.Optional[LogoutRequestMode]
            Whether the refresh token is submitted in the JSON response, or in a httpOnly cookie.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.authentication.logout()


        asyncio.run(main())
        """
        _response = await self._raw_client.logout(
            refresh_token=refresh_token, mode=mode, request_options=request_options
        )
        return _response.data

    async def password_request(self, *, email: str, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Request a reset password email to be send.

        Parameters
        ----------
        email : str
            Email address of the user you're requesting a reset for.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.authentication.password_request(
                email="admin@example.com",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.password_request(email=email, request_options=request_options)
        return _response.data

    async def password_reset(
        self, *, token: str, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        The request a password reset endpoint sends an email with a link to the admin app which in turn uses this endpoint to allow the user to reset their password.

        Parameters
        ----------
        token : str
            One-time use JWT token that is used to verify the user.

        password : str
            New password for the user.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.authentication.password_reset(
                token="eyJ0eXAiOiJKV1Qi...",
                password="password",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.password_reset(
            token=token, password=password, request_options=request_options
        )
        return _response.data

    async def oauth(self, *, request_options: typing.Optional[RequestOptions] = None) -> OauthResponse:
        """
        List configured OAuth providers.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OauthResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.authentication.oauth()


        asyncio.run(main())
        """
        _response = await self._raw_client.oauth(request_options=request_options)
        return _response.data

    async def oauth_provider(
        self,
        provider: str,
        *,
        redirect: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OauthProviderResponse:
        """
        Start OAuth flow using the specified provider

        Parameters
        ----------
        provider : str
            Key of the activated OAuth provider.

        redirect : typing.Optional[str]
            Where to redirect on successful login.<br/>If set the authentication details are set inside cookies otherwise a JSON is returned.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OauthProviderResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.authentication.oauth_provider(
                provider="provider",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.oauth_provider(provider, redirect=redirect, request_options=request_options)
        return _response.data
