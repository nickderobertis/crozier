

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.reset_password_response import ResetPasswordResponse
from ..types.token_pair import TokenPair
from ..types.user_out import UserOut
from .raw_client import AsyncRawAuthClient, RawAuthClient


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

    def signup(
        self,
        *,
        email: str,
        password: str,
        display_name: typing.Optional[str] = OMIT,
        locale: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TokenPair:
        """
        Create an account and sign in immediately.

        No email verification step: nothing here is sent by email, and a
        verification flow on a local, on-premise system would add a mail server to
        the deployment for no security the deployment actually gains.

        Parameters
        ----------
        email : str

        password : str

        display_name : typing.Optional[str]

        locale : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TokenPair
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.auth.signup(
            email="email",
            password="password",
        )
        """
        _response = self._raw_client.signup(
            email=email, password=password, display_name=display_name, locale=locale, request_options=request_options
        )
        return _response.data

    def login(self, *, email: str, password: str, request_options: typing.Optional[RequestOptions] = None) -> TokenPair:
        """
        Exchange an email and password for a token pair.

        Parameters
        ----------
        email : str

        password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TokenPair
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.auth.login(
            email="email",
            password="password",
        )
        """
        _response = self._raw_client.login(email=email, password=password, request_options=request_options)
        return _response.data

    def reset_password(
        self, *, email: str, new_password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ResetPasswordResponse:
        """
        Set a new password directly from an email address — demo shortcut.

        No emailed token, no proof the requester owns the inbox: whoever submits an
        email gets to set that account's password. Fine for a local demo where
        nobody else can reach this API; the moment this is reachable by anyone but
        the account holder, this needs a time-limited emailed token in front of it.

        The response is identical whether or not the email has an account, for the
        same reason the module docstring gives for login: a reset endpoint that
        answers differently for known/unknown emails is an account-enumeration
        oracle.

        Parameters
        ----------
        email : str

        new_password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResetPasswordResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.auth.reset_password(
            email="email",
            new_password="new_password",
        )
        """
        _response = self._raw_client.reset_password(
            email=email, new_password=new_password, request_options=request_options
        )
        return _response.data

    def refresh(self, *, refresh_token: str, request_options: typing.Optional[RequestOptions] = None) -> TokenPair:
        """
        Trade a refresh token for a new pair.

        Both tokens are reissued, so a session that stays active never has to log in
        again, while an abandoned one expires on the refresh token's clock.

        Parameters
        ----------
        refresh_token : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TokenPair
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.auth.refresh(
            refresh_token="refresh_token",
        )
        """
        _response = self._raw_client.refresh(refresh_token=refresh_token, request_options=request_options)
        return _response.data

    def me(self, *, request_options: typing.Optional[RequestOptions] = None) -> UserOut:
        """
        The signed-in user. The frontend's route guard calls this on load.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserOut
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.auth.me()
        """
        _response = self._raw_client.me(request_options=request_options)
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

    async def signup(
        self,
        *,
        email: str,
        password: str,
        display_name: typing.Optional[str] = OMIT,
        locale: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TokenPair:
        """
        Create an account and sign in immediately.

        No email verification step: nothing here is sent by email, and a
        verification flow on a local, on-premise system would add a mail server to
        the deployment for no security the deployment actually gains.

        Parameters
        ----------
        email : str

        password : str

        display_name : typing.Optional[str]

        locale : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TokenPair
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.auth.signup(
                email="email",
                password="password",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.signup(
            email=email, password=password, display_name=display_name, locale=locale, request_options=request_options
        )
        return _response.data

    async def login(
        self, *, email: str, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> TokenPair:
        """
        Exchange an email and password for a token pair.

        Parameters
        ----------
        email : str

        password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TokenPair
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.auth.login(
                email="email",
                password="password",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.login(email=email, password=password, request_options=request_options)
        return _response.data

    async def reset_password(
        self, *, email: str, new_password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ResetPasswordResponse:
        """
        Set a new password directly from an email address — demo shortcut.

        No emailed token, no proof the requester owns the inbox: whoever submits an
        email gets to set that account's password. Fine for a local demo where
        nobody else can reach this API; the moment this is reachable by anyone but
        the account holder, this needs a time-limited emailed token in front of it.

        The response is identical whether or not the email has an account, for the
        same reason the module docstring gives for login: a reset endpoint that
        answers differently for known/unknown emails is an account-enumeration
        oracle.

        Parameters
        ----------
        email : str

        new_password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResetPasswordResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.auth.reset_password(
                email="email",
                new_password="new_password",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.reset_password(
            email=email, new_password=new_password, request_options=request_options
        )
        return _response.data

    async def refresh(
        self, *, refresh_token: str, request_options: typing.Optional[RequestOptions] = None
    ) -> TokenPair:
        """
        Trade a refresh token for a new pair.

        Both tokens are reissued, so a session that stays active never has to log in
        again, while an abandoned one expires on the refresh token's clock.

        Parameters
        ----------
        refresh_token : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TokenPair
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.auth.refresh(
                refresh_token="refresh_token",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.refresh(refresh_token=refresh_token, request_options=request_options)
        return _response.data

    async def me(self, *, request_options: typing.Optional[RequestOptions] = None) -> UserOut:
        """
        The signed-in user. The frontend's route guard calls this on load.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserOut
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.auth.me()


        asyncio.run(main())
        """
        _response = await self._raw_client.me(request_options=request_options)
        return _response.data
