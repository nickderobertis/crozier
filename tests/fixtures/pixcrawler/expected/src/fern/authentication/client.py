

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.profile_sync_response import ProfileSyncResponse
from ..types.token_response import TokenResponse
from ..types.token_verification_response import TokenVerificationResponse
from ..types.user_response import UserResponse
from .raw_client import AsyncRawAuthenticationClient, RawAuthenticationClient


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

    def login_user(
        self, *, email: str, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> TokenResponse:
        """
        Authenticate user with email and password via Supabase Auth. Returns Supabase JWT tokens.

        Parameters
        ----------
        email : str
            User email address

        password : str
            User password

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TokenResponse
            Login successful

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.authentication.login_user(
            email="user@example.com",
            password="password",
        )
        """
        _response = self._raw_client.login_user(email=email, password=password, request_options=request_options)
        return _response.data

    def get_current_user_profile(self, *, request_options: typing.Optional[RequestOptions] = None) -> UserResponse:
        """
        Retrieve the authenticated user's profile information from Supabase Auth.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserResponse
            Successfully retrieved user profile

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.authentication.get_current_user_profile()
        """
        _response = self._raw_client.get_current_user_profile(request_options=request_options)
        return _response.data

    def verify_auth_token(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TokenVerificationResponse:
        """
        Validate a Supabase JWT token and return user information if valid.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TokenVerificationResponse
            Token is valid

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.authentication.verify_auth_token()
        """
        _response = self._raw_client.verify_auth_token(request_options=request_options)
        return _response.data

    def sync_user_profile(self, *, request_options: typing.Optional[RequestOptions] = None) -> ProfileSyncResponse:
        """
        Synchronize user profile data from Supabase Auth to the profiles table.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProfileSyncResponse
            Profile synchronized successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.authentication.sync_user_profile()
        """
        _response = self._raw_client.sync_user_profile(request_options=request_options)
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

    async def login_user(
        self, *, email: str, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> TokenResponse:
        """
        Authenticate user with email and password via Supabase Auth. Returns Supabase JWT tokens.

        Parameters
        ----------
        email : str
            User email address

        password : str
            User password

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TokenResponse
            Login successful

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.authentication.login_user(
                email="user@example.com",
                password="password",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.login_user(email=email, password=password, request_options=request_options)
        return _response.data

    async def get_current_user_profile(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UserResponse:
        """
        Retrieve the authenticated user's profile information from Supabase Auth.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserResponse
            Successfully retrieved user profile

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.authentication.get_current_user_profile()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_current_user_profile(request_options=request_options)
        return _response.data

    async def verify_auth_token(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TokenVerificationResponse:
        """
        Validate a Supabase JWT token and return user information if valid.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TokenVerificationResponse
            Token is valid

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.authentication.verify_auth_token()


        asyncio.run(main())
        """
        _response = await self._raw_client.verify_auth_token(request_options=request_options)
        return _response.data

    async def sync_user_profile(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProfileSyncResponse:
        """
        Synchronize user profile data from Supabase Auth to the profiles table.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProfileSyncResponse
            Profile synchronized successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.authentication.sync_user_profile()


        asyncio.run(main())
        """
        _response = await self._raw_client.sync_user_profile(request_options=request_options)
        return _response.data
