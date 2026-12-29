

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawAuthenticationClient, RawAuthenticationClient
from .types.auth_controller_get_user_response import AuthControllerGetUserResponse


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

    def auth_controller_get_user(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AuthControllerGetUserResponse:
        """
        Retrieves current user state, whether someone is logged in or not a 200 result is provided. This is used in the frontend to determine whether certain aspects should be shown.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthControllerGetUserResponse


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.authentication.auth_controller_get_user()
        """
        _response = self._raw_client.auth_controller_get_user(request_options=request_options)
        return _response.data

    def auth_controller_login(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Redirects user to the correct authorization server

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.authentication.auth_controller_login()
        """
        _response = self._raw_client.auth_controller_login(request_options=request_options)
        return _response.data

    def auth_controller_logout(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Removes session information and redirects user the root of the frontend (`auth.redirectURL`)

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.authentication.auth_controller_logout()
        """
        _response = self._raw_client.auth_controller_logout(request_options=request_options)
        return _response.data

    def auth_controller_callback(
        self,
        *,
        state: typing.Optional[str] = None,
        code: typing.Optional[str] = None,
        access_token: typing.Optional[str] = None,
        token_type: typing.Optional[str] = None,
        expires_in: typing.Optional[str] = None,
        id_token: typing.Optional[str] = None,
        code_verifier: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Users are redirected from the authorization server to this endpoint which will redirect them to the frontend (`auth.redirectURL`)

        Parameters
        ----------
        state : typing.Optional[str]
            The state parameter

        code : typing.Optional[str]
            The authorization code

        access_token : typing.Optional[str]
            The access token

        token_type : typing.Optional[str]
            The token type

        expires_in : typing.Optional[str]
            The token expiration in seconds

        id_token : typing.Optional[str]
            The ID token

        code_verifier : typing.Optional[str]
            The code verifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.authentication.auth_controller_callback(
            state="randomState",
            code="code",
            token_type="Bearer",
            code_verifier="randomChallengeVerifier",
        )
        """
        _response = self._raw_client.auth_controller_callback(
            state=state,
            code=code,
            access_token=access_token,
            token_type=token_type,
            expires_in=expires_in,
            id_token=id_token,
            code_verifier=code_verifier,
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

    async def auth_controller_get_user(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AuthControllerGetUserResponse:
        """
        Retrieves current user state, whether someone is logged in or not a 200 result is provided. This is used in the frontend to determine whether certain aspects should be shown.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthControllerGetUserResponse


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.authentication.auth_controller_get_user()


        asyncio.run(main())
        """
        _response = await self._raw_client.auth_controller_get_user(request_options=request_options)
        return _response.data

    async def auth_controller_login(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Redirects user to the correct authorization server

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.authentication.auth_controller_login()


        asyncio.run(main())
        """
        _response = await self._raw_client.auth_controller_login(request_options=request_options)
        return _response.data

    async def auth_controller_logout(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Removes session information and redirects user the root of the frontend (`auth.redirectURL`)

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.authentication.auth_controller_logout()


        asyncio.run(main())
        """
        _response = await self._raw_client.auth_controller_logout(request_options=request_options)
        return _response.data

    async def auth_controller_callback(
        self,
        *,
        state: typing.Optional[str] = None,
        code: typing.Optional[str] = None,
        access_token: typing.Optional[str] = None,
        token_type: typing.Optional[str] = None,
        expires_in: typing.Optional[str] = None,
        id_token: typing.Optional[str] = None,
        code_verifier: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Users are redirected from the authorization server to this endpoint which will redirect them to the frontend (`auth.redirectURL`)

        Parameters
        ----------
        state : typing.Optional[str]
            The state parameter

        code : typing.Optional[str]
            The authorization code

        access_token : typing.Optional[str]
            The access token

        token_type : typing.Optional[str]
            The token type

        expires_in : typing.Optional[str]
            The token expiration in seconds

        id_token : typing.Optional[str]
            The ID token

        code_verifier : typing.Optional[str]
            The code verifier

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.authentication.auth_controller_callback(
                state="randomState",
                code="code",
                token_type="Bearer",
                code_verifier="randomChallengeVerifier",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.auth_controller_callback(
            state=state,
            code=code,
            access_token=access_token,
            token_type=token_type,
            expires_in=expires_in,
            id_token=id_token,
            code_verifier=code_verifier,
            request_options=request_options,
        )
        return _response.data
