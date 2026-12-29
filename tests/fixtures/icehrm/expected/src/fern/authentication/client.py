

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawAuthenticationClient, RawAuthenticationClient
from .types.post_oauth_token_response import PostOauthTokenResponse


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

    def get_o_auth_access_token(
        self,
        *,
        grant_type: str,
        client_id: str,
        client_secret: str,
        username: str,
        password: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostOauthTokenResponse:
        """
        Authenticate user and obtain access token

        Parameters
        ----------
        grant_type : str

        client_id : str

        client_secret : str

        username : str

        password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostOauthTokenResponse
            Successful authentication

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.authentication.get_o_auth_access_token(
            grant_type="password",
            client_id="client_id",
            client_secret="client_secret",
            username="username",
            password="password",
        )
        """
        _response = self._raw_client.get_o_auth_access_token(
            grant_type=grant_type,
            client_id=client_id,
            client_secret=client_secret,
            username=username,
            password=password,
            request_options=request_options,
        )
        return _response.data

    def update_user_password(
        self,
        *,
        current_password: typing.Optional[str] = OMIT,
        new_password: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        current_password : typing.Optional[str]

        new_password : typing.Optional[str]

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
        )
        client.authentication.update_user_password()
        """
        _response = self._raw_client.update_user_password(
            current_password=current_password, new_password=new_password, request_options=request_options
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

    async def get_o_auth_access_token(
        self,
        *,
        grant_type: str,
        client_id: str,
        client_secret: str,
        username: str,
        password: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostOauthTokenResponse:
        """
        Authenticate user and obtain access token

        Parameters
        ----------
        grant_type : str

        client_id : str

        client_secret : str

        username : str

        password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostOauthTokenResponse
            Successful authentication

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.authentication.get_o_auth_access_token(
                grant_type="password",
                client_id="client_id",
                client_secret="client_secret",
                username="username",
                password="password",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_o_auth_access_token(
            grant_type=grant_type,
            client_id=client_id,
            client_secret=client_secret,
            username=username,
            password=password,
            request_options=request_options,
        )
        return _response.data

    async def update_user_password(
        self,
        *,
        current_password: typing.Optional[str] = OMIT,
        new_password: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        current_password : typing.Optional[str]

        new_password : typing.Optional[str]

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
        )


        async def main() -> None:
            await client.authentication.update_user_password()


        asyncio.run(main())
        """
        _response = await self._raw_client.update_user_password(
            current_password=current_password, new_password=new_password, request_options=request_options
        )
        return _response.data
