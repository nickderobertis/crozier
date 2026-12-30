

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.register_response import RegisterResponse
from ..types.token_response import TokenResponse
from .raw_client import AsyncRawAuthenticationClient, RawAuthenticationClient
from .types.o_auth_login_request_provider import OAuthLoginRequestProvider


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

    def register(
        self,
        *,
        email: str,
        password: str,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RegisterResponse:
        """
        Register a new user with email and password.

        Parameters
        ----------
        email : str

        password : str

        name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RegisterResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.authentication.register(
            email="email",
            password="password",
        )
        """
        _response = self._raw_client.register(
            email=email, password=password, name=name, request_options=request_options
        )
        return _response.data

    def verify_email(
        self, *, token: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, str]:
        """
        Verify email address via token from verification link.

        Parameters
        ----------
        token : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, str]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.authentication.verify_email(
            token="token",
        )
        """
        _response = self._raw_client.verify_email(token=token, request_options=request_options)
        return _response.data

    def resend_verification_email(
        self, *, email: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, str]:
        """
        Resend a verification email for an existing unverified user.

        Parameters
        ----------
        email : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, str]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.authentication.resend_verification_email(
            email="email",
        )
        """
        _response = self._raw_client.resend_verification_email(email=email, request_options=request_options)
        return _response.data

    def email_login(
        self, *, email: str, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> TokenResponse:
        """
        Login with email and password.

        Parameters
        ----------
        email : str

        password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TokenResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.authentication.email_login(
            email="email",
            password="password",
        )
        """
        _response = self._raw_client.email_login(email=email, password=password, request_options=request_options)
        return _response.data

    def oauth_login(
        self,
        *,
        provider: OAuthLoginRequestProvider,
        access_token: str,
        email: str,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TokenResponse:
        """
        OAuth login — verify provider token, create/update user.

        Parameters
        ----------
        provider : OAuthLoginRequestProvider

        access_token : str

        email : str

        name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TokenResponse
            Successful Response

        Examples
        --------
        from fern.authentication import OAuthLoginRequestProvider

        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.authentication.oauth_login(
            provider=OAuthLoginRequestProvider.GOOGLE,
            access_token="access_token",
            email="email",
        )
        """
        _response = self._raw_client.oauth_login(
            provider=provider, access_token=access_token, email=email, name=name, request_options=request_options
        )
        return _response.data

    def refresh_token(
        self, *, refresh_token: str, request_options: typing.Optional[RequestOptions] = None
    ) -> TokenResponse:
        """
        Refresh access token using refresh token.

        Parameters
        ----------
        refresh_token : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TokenResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.authentication.refresh_token(
            refresh_token="refresh_token",
        )
        """
        _response = self._raw_client.refresh_token(refresh_token=refresh_token, request_options=request_options)
        return _response.data

    def logout(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Logout — client should remove tokens from localStorage.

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

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.authentication.logout()
        """
        _response = self._raw_client.logout(request_options=request_options)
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

    async def register(
        self,
        *,
        email: str,
        password: str,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RegisterResponse:
        """
        Register a new user with email and password.

        Parameters
        ----------
        email : str

        password : str

        name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RegisterResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.authentication.register(
                email="email",
                password="password",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.register(
            email=email, password=password, name=name, request_options=request_options
        )
        return _response.data

    async def verify_email(
        self, *, token: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, str]:
        """
        Verify email address via token from verification link.

        Parameters
        ----------
        token : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, str]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.authentication.verify_email(
                token="token",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.verify_email(token=token, request_options=request_options)
        return _response.data

    async def resend_verification_email(
        self, *, email: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, str]:
        """
        Resend a verification email for an existing unverified user.

        Parameters
        ----------
        email : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, str]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.authentication.resend_verification_email(
                email="email",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.resend_verification_email(email=email, request_options=request_options)
        return _response.data

    async def email_login(
        self, *, email: str, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> TokenResponse:
        """
        Login with email and password.

        Parameters
        ----------
        email : str

        password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TokenResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.authentication.email_login(
                email="email",
                password="password",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.email_login(email=email, password=password, request_options=request_options)
        return _response.data

    async def oauth_login(
        self,
        *,
        provider: OAuthLoginRequestProvider,
        access_token: str,
        email: str,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TokenResponse:
        """
        OAuth login — verify provider token, create/update user.

        Parameters
        ----------
        provider : OAuthLoginRequestProvider

        access_token : str

        email : str

        name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TokenResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern.authentication import OAuthLoginRequestProvider

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.authentication.oauth_login(
                provider=OAuthLoginRequestProvider.GOOGLE,
                access_token="access_token",
                email="email",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.oauth_login(
            provider=provider, access_token=access_token, email=email, name=name, request_options=request_options
        )
        return _response.data

    async def refresh_token(
        self, *, refresh_token: str, request_options: typing.Optional[RequestOptions] = None
    ) -> TokenResponse:
        """
        Refresh access token using refresh token.

        Parameters
        ----------
        refresh_token : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TokenResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.authentication.refresh_token(
                refresh_token="refresh_token",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.refresh_token(refresh_token=refresh_token, request_options=request_options)
        return _response.data

    async def logout(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Logout — client should remove tokens from localStorage.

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

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.authentication.logout()


        asyncio.run(main())
        """
        _response = await self._raw_client.logout(request_options=request_options)
        return _response.data
