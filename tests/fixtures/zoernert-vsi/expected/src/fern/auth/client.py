

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawAuthClient, RawAuthClient
from .types.post_auth_login_response import PostAuthLoginResponse
from .types.post_auth_register_response import PostAuthRegisterResponse


OMIT = typing.cast(typing.Any, ...)


class AuthClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAuthClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAuthClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAuthClient
        """
        return self._raw_client

    def register_a_new_user(
        self,
        *,
        username: str,
        password: str,
        email: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostAuthRegisterResponse:
        """
        Parameters
        ----------
        username : str

        password : str

        email : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostAuthRegisterResponse
            User created successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.auth.register_a_new_user(
            username="username",
            password="password",
        )
        """
        _response = self._raw_client.register_a_new_user(
            username=username, password=password, email=email, request_options=request_options
        )
        return _response.data

    def login_a_user(
        self, *, username: str, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> PostAuthLoginResponse:
        """
        Parameters
        ----------
        username : str

        password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostAuthLoginResponse
            Login successful

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.auth.login_a_user(
            username="username",
            password="password",
        )
        """
        _response = self._raw_client.login_a_user(username=username, password=password, request_options=request_options)
        return _response.data


class AsyncAuthClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAuthClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAuthClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAuthClient
        """
        return self._raw_client

    async def register_a_new_user(
        self,
        *,
        username: str,
        password: str,
        email: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostAuthRegisterResponse:
        """
        Parameters
        ----------
        username : str

        password : str

        email : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostAuthRegisterResponse
            User created successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.auth.register_a_new_user(
                username="username",
                password="password",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.register_a_new_user(
            username=username, password=password, email=email, request_options=request_options
        )
        return _response.data

    async def login_a_user(
        self, *, username: str, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> PostAuthLoginResponse:
        """
        Parameters
        ----------
        username : str

        password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostAuthLoginResponse
            Login successful

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.auth.login_a_user(
                username="username",
                password="password",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.login_a_user(
            username=username, password=password, request_options=request_options
        )
        return _response.data
