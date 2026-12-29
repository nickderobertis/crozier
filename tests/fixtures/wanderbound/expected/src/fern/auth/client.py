

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.auth_state import AuthState
from ..types.local_user import LocalUser
from ..types.user_public import UserPublic
from .raw_client import AsyncRawAuthClient, RawAuthClient
from .types.authenticate_request_provider import AuthenticateRequestProvider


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

    def logout(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.auth.logout()
        """
        _response = self._raw_client.logout(request_options=request_options)
        return _response.data

    def state(self, *, request_options: typing.Optional[RequestOptions] = None) -> AuthState:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthState
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.auth.state()
        """
        _response = self._raw_client.state(request_options=request_options)
        return _response.data

    def list_local_users(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[LocalUser]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[LocalUser]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.auth.list_local_users()
        """
        _response = self._raw_client.list_local_users(request_options=request_options)
        return _response.data

    def login_local_user(self, uid: int, *, request_options: typing.Optional[RequestOptions] = None) -> UserPublic:
        """
        Parameters
        ----------
        uid : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserPublic
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.auth.login_local_user(
            uid=1,
        )
        """
        _response = self._raw_client.login_local_user(uid, request_options=request_options)
        return _response.data

    def authenticate(
        self,
        provider: AuthenticateRequestProvider,
        *,
        credential: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Optional[UserPublic]:
        """
        Parameters
        ----------
        provider : AuthenticateRequestProvider

        credential : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[UserPublic]
            Successful Response

        Examples
        --------
        from fern.auth import AuthenticateRequestProvider

        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.auth.authenticate(
            provider=AuthenticateRequestProvider.GOOGLE,
            credential="credential",
        )
        """
        _response = self._raw_client.authenticate(provider, credential=credential, request_options=request_options)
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

    async def logout(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.auth.logout()


        asyncio.run(main())
        """
        _response = await self._raw_client.logout(request_options=request_options)
        return _response.data

    async def state(self, *, request_options: typing.Optional[RequestOptions] = None) -> AuthState:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthState
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.auth.state()


        asyncio.run(main())
        """
        _response = await self._raw_client.state(request_options=request_options)
        return _response.data

    async def list_local_users(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[LocalUser]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[LocalUser]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.auth.list_local_users()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_local_users(request_options=request_options)
        return _response.data

    async def login_local_user(
        self, uid: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UserPublic:
        """
        Parameters
        ----------
        uid : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserPublic
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.auth.login_local_user(
                uid=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.login_local_user(uid, request_options=request_options)
        return _response.data

    async def authenticate(
        self,
        provider: AuthenticateRequestProvider,
        *,
        credential: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Optional[UserPublic]:
        """
        Parameters
        ----------
        provider : AuthenticateRequestProvider

        credential : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[UserPublic]
            Successful Response

        Examples
        --------
        import asyncio

        from fern.auth import AuthenticateRequestProvider

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.auth.authenticate(
                provider=AuthenticateRequestProvider.GOOGLE,
                credential="credential",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.authenticate(
            provider, credential=credential, request_options=request_options
        )
        return _response.data
