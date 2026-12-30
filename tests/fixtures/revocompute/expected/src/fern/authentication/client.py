

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.current_user import CurrentUser
from ..types.login_response import LoginResponse
from ..types.session_token import SessionToken
from .raw_client import AsyncRawAuthenticationClient, RawAuthenticationClient
from .types.logout_response import LogoutResponse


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
        self, *, username: str, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> LoginResponse:
        """
        Exchange a username or email address and password for a time-limited Bearer token. Copy the response token into the Authorize dialog.

        Parameters
        ----------
        username : str
            Username or email address

        password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LoginResponse
            Authenticated

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.authentication.login(
            username="researcher",
            password="your-password",
        )
        """
        _response = self._raw_client.login(username=username, password=password, request_options=request_options)
        return _response.data

    def logout(self, *, request_options: typing.Optional[RequestOptions] = None) -> LogoutResponse:
        """
        Clear the auth cookie for the caller. A request authenticated with a Bearer token or API key also invalidates every token for the current user. A cookie-authenticated request is rejected with 403 unless it also presents a Bearer token (CSRF gate).

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LogoutResponse
            Cookie cleared

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.authentication.logout()
        """
        _response = self._raw_client.logout(request_options=request_options)
        return _response.data

    def get_current_user(self, *, request_options: typing.Optional[RequestOptions] = None) -> CurrentUser:
        """
        Accepts the same HttpOnly session cookie, Bearer token, or API key as other authenticated reads. A missing, expired, or invalid credential returns the generic 401 response.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CurrentUser
            Current authenticated user

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.authentication.get_current_user()
        """
        _response = self._raw_client.get_current_user(request_options=request_options)
        return _response.data

    def get_session_token(self, *, request_options: typing.Optional[RequestOptions] = None) -> SessionToken:
        """
        Accepts a same-origin session cookie or existing Bearer token. API keys cannot be exchanged for the stronger web-session credential.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SessionToken
            Fresh session token

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.authentication.get_session_token()
        """
        _response = self._raw_client.get_session_token(request_options=request_options)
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
        self, *, username: str, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> LoginResponse:
        """
        Exchange a username or email address and password for a time-limited Bearer token. Copy the response token into the Authorize dialog.

        Parameters
        ----------
        username : str
            Username or email address

        password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LoginResponse
            Authenticated

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.authentication.login(
                username="researcher",
                password="your-password",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.login(username=username, password=password, request_options=request_options)
        return _response.data

    async def logout(self, *, request_options: typing.Optional[RequestOptions] = None) -> LogoutResponse:
        """
        Clear the auth cookie for the caller. A request authenticated with a Bearer token or API key also invalidates every token for the current user. A cookie-authenticated request is rejected with 403 unless it also presents a Bearer token (CSRF gate).

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LogoutResponse
            Cookie cleared

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.authentication.logout()


        asyncio.run(main())
        """
        _response = await self._raw_client.logout(request_options=request_options)
        return _response.data

    async def get_current_user(self, *, request_options: typing.Optional[RequestOptions] = None) -> CurrentUser:
        """
        Accepts the same HttpOnly session cookie, Bearer token, or API key as other authenticated reads. A missing, expired, or invalid credential returns the generic 401 response.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CurrentUser
            Current authenticated user

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.authentication.get_current_user()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_current_user(request_options=request_options)
        return _response.data

    async def get_session_token(self, *, request_options: typing.Optional[RequestOptions] = None) -> SessionToken:
        """
        Accepts a same-origin session cookie or existing Bearer token. API keys cannot be exchanged for the stronger web-session credential.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SessionToken
            Fresh session token

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.authentication.get_session_token()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_session_token(request_options=request_options)
        return _response.data
