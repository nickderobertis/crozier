

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.auth_result import AuthResult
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

    def open_auth_login_post(
        self, *, account: str, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AuthResult:
        """
        Authenticate with account name and password.

        If successful, an authentication token is returned that can be
        used for subsequent calls to protected routes.

        Parameters
        ----------
        account : str

        password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthResult
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )
        client.authentication.open_auth_login_post(
            account="account",
            password="password",
        )
        """
        _response = self._raw_client.open_auth_login_post(
            account=account, password=password, request_options=request_options
        )
        return _response.data

    def open_auth_oauth_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        The `id` must be a configured OAuth provider. This requests
        will redirect the client to the configured provider. After
        authentication there, the provider will redirect back to
        sharry.

        This only works, if sharry uses TLS (https), and the correct
        callback-url is configured at the provider.

        Parameters
        ----------
        id : str
            A share identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )
        client.authentication.open_auth_oauth_id(
            id="id",
        )
        """
        _response = self._raw_client.open_auth_oauth_id(id, request_options=request_options)
        return _response.data

    def open_auth_oauth_id_resume(
        self, id: str, *, code: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        This endpoint is for OAuth2 providers when delegating control
        back to sharry. At this stage, sharry will do basic validation
        and then finishes logging into the application.

        Parameters
        ----------
        id : str
            A share identifier

        code : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )
        client.authentication.open_auth_oauth_id_resume(
            id="id",
        )
        """
        _response = self._raw_client.open_auth_oauth_id_resume(id, code=code, request_options=request_options)
        return _response.data

    def open_auth_proxy(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        When using an authenticating proxy in front, this login route
        can be used to rely on trusted request headers to perform
        login.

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
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )
        client.authentication.open_auth_proxy()
        """
        _response = self._raw_client.open_auth_proxy(request_options=request_options)
        return _response.data

    def sec_auth_session(self, *, request_options: typing.Optional[RequestOptions] = None) -> AuthResult:
        """
        Authenticate with a token. This can be used to get a new
        authentication token based on another valid one.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthResult
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )
        client.authentication.sec_auth_session()
        """
        _response = self._raw_client.sec_auth_session(request_options=request_options)
        return _response.data

    def sec_auth_logout(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        This route informs the server about a logout. This is not
        strictly necessary.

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
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )
        client.authentication.sec_auth_logout()
        """
        _response = self._raw_client.sec_auth_logout(request_options=request_options)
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

    async def open_auth_login_post(
        self, *, account: str, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AuthResult:
        """
        Authenticate with account name and password.

        If successful, an authentication token is returned that can be
        used for subsequent calls to protected routes.

        Parameters
        ----------
        account : str

        password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthResult
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.authentication.open_auth_login_post(
                account="account",
                password="password",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.open_auth_login_post(
            account=account, password=password, request_options=request_options
        )
        return _response.data

    async def open_auth_oauth_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        The `id` must be a configured OAuth provider. This requests
        will redirect the client to the configured provider. After
        authentication there, the provider will redirect back to
        sharry.

        This only works, if sharry uses TLS (https), and the correct
        callback-url is configured at the provider.

        Parameters
        ----------
        id : str
            A share identifier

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
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.authentication.open_auth_oauth_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.open_auth_oauth_id(id, request_options=request_options)
        return _response.data

    async def open_auth_oauth_id_resume(
        self, id: str, *, code: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        This endpoint is for OAuth2 providers when delegating control
        back to sharry. At this stage, sharry will do basic validation
        and then finishes logging into the application.

        Parameters
        ----------
        id : str
            A share identifier

        code : typing.Optional[str]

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
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.authentication.open_auth_oauth_id_resume(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.open_auth_oauth_id_resume(id, code=code, request_options=request_options)
        return _response.data

    async def open_auth_proxy(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        When using an authenticating proxy in front, this login route
        can be used to rely on trusted request headers to perform
        login.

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
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.authentication.open_auth_proxy()


        asyncio.run(main())
        """
        _response = await self._raw_client.open_auth_proxy(request_options=request_options)
        return _response.data

    async def sec_auth_session(self, *, request_options: typing.Optional[RequestOptions] = None) -> AuthResult:
        """
        Authenticate with a token. This can be used to get a new
        authentication token based on another valid one.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthResult
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.authentication.sec_auth_session()


        asyncio.run(main())
        """
        _response = await self._raw_client.sec_auth_session(request_options=request_options)
        return _response.data

    async def sec_auth_logout(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        This route informs the server about a logout. This is not
        strictly necessary.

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
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.authentication.sec_auth_logout()


        asyncio.run(main())
        """
        _response = await self._raw_client.sec_auth_logout(request_options=request_options)
        return _response.data
