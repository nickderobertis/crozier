

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.auth_status import AuthStatus
from ..types.auth_success import AuthSuccess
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

    def get_auth_status(self, *, request_options: typing.Optional[RequestOptions] = None) -> AuthStatus:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthStatus
            Authentication state

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.authentication.get_auth_status()
        """
        _response = self._raw_client.get_auth_status(request_options=request_options)
        return _response.data

    def post_auth_setup(self, *, password: str, request_options: typing.Optional[RequestOptions] = None) -> AuthSuccess:
        """
        Parameters
        ----------
        password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthSuccess
            Operation completed

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.authentication.post_auth_setup(
            password="password",
        )
        """
        _response = self._raw_client.post_auth_setup(password=password, request_options=request_options)
        return _response.data

    def post_auth_login(self, *, password: str, request_options: typing.Optional[RequestOptions] = None) -> AuthSuccess:
        """
        Parameters
        ----------
        password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthSuccess
            Operation completed

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.authentication.post_auth_login(
            password="password",
        )
        """
        _response = self._raw_client.post_auth_login(password=password, request_options=request_options)
        return _response.data

    def post_auth_change_password(
        self, *, current_password: str, new_password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AuthSuccess:
        """
        Parameters
        ----------
        current_password : str

        new_password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthSuccess
            Operation completed

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.authentication.post_auth_change_password(
            current_password="currentPassword",
            new_password="newPassword",
        )
        """
        _response = self._raw_client.post_auth_change_password(
            current_password=current_password, new_password=new_password, request_options=request_options
        )
        return _response.data

    def post_auth_logout(self, *, request_options: typing.Optional[RequestOptions] = None) -> AuthSuccess:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthSuccess
            Operation completed

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.authentication.post_auth_logout()
        """
        _response = self._raw_client.post_auth_logout(request_options=request_options)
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

    async def get_auth_status(self, *, request_options: typing.Optional[RequestOptions] = None) -> AuthStatus:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthStatus
            Authentication state

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.authentication.get_auth_status()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_auth_status(request_options=request_options)
        return _response.data

    async def post_auth_setup(
        self, *, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AuthSuccess:
        """
        Parameters
        ----------
        password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthSuccess
            Operation completed

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.authentication.post_auth_setup(
                password="password",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_auth_setup(password=password, request_options=request_options)
        return _response.data

    async def post_auth_login(
        self, *, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AuthSuccess:
        """
        Parameters
        ----------
        password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthSuccess
            Operation completed

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.authentication.post_auth_login(
                password="password",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_auth_login(password=password, request_options=request_options)
        return _response.data

    async def post_auth_change_password(
        self, *, current_password: str, new_password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AuthSuccess:
        """
        Parameters
        ----------
        current_password : str

        new_password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthSuccess
            Operation completed

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.authentication.post_auth_change_password(
                current_password="currentPassword",
                new_password="newPassword",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_auth_change_password(
            current_password=current_password, new_password=new_password, request_options=request_options
        )
        return _response.data

    async def post_auth_logout(self, *, request_options: typing.Optional[RequestOptions] = None) -> AuthSuccess:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthSuccess
            Operation completed

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.authentication.post_auth_logout()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_auth_logout(request_options=request_options)
        return _response.data
