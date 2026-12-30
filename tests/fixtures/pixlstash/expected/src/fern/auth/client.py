

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.message_response import MessageResponse
from ..types.registration_status_response import RegistrationStatusResponse
from ..types.session_status_response import SessionStatusResponse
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

    def check_session(self, *, request_options: typing.Optional[RequestOptions] = None) -> SessionStatusResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SessionStatusResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.auth.check_session()
        """
        _response = self._raw_client.check_session(request_options=request_options)
        return _response.data

    def check_registration(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RegistrationStatusResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RegistrationStatusResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.auth.check_registration()
        """
        _response = self._raw_client.check_registration(request_options=request_options)
        return _response.data

    def login(
        self,
        *,
        username: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        token: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MessageResponse:
        """
        Parameters
        ----------
        username : typing.Optional[str]
            Username is required

        password : typing.Optional[str]
            Password must be at least 8 characters long

        token : typing.Optional[str]
            API token for authentication

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MessageResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.auth.login()
        """
        _response = self._raw_client.login(
            username=username, password=password, token=token, request_options=request_options
        )
        return _response.data

    def logout(self, *, request_options: typing.Optional[RequestOptions] = None) -> MessageResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MessageResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.auth.logout()
        """
        _response = self._raw_client.logout(request_options=request_options)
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

    async def check_session(self, *, request_options: typing.Optional[RequestOptions] = None) -> SessionStatusResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SessionStatusResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.auth.check_session()


        asyncio.run(main())
        """
        _response = await self._raw_client.check_session(request_options=request_options)
        return _response.data

    async def check_registration(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RegistrationStatusResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RegistrationStatusResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.auth.check_registration()


        asyncio.run(main())
        """
        _response = await self._raw_client.check_registration(request_options=request_options)
        return _response.data

    async def login(
        self,
        *,
        username: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        token: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MessageResponse:
        """
        Parameters
        ----------
        username : typing.Optional[str]
            Username is required

        password : typing.Optional[str]
            Password must be at least 8 characters long

        token : typing.Optional[str]
            API token for authentication

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MessageResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.auth.login()


        asyncio.run(main())
        """
        _response = await self._raw_client.login(
            username=username, password=password, token=token, request_options=request_options
        )
        return _response.data

    async def logout(self, *, request_options: typing.Optional[RequestOptions] = None) -> MessageResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MessageResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.auth.logout()


        asyncio.run(main())
        """
        _response = await self._raw_client.logout(request_options=request_options)
        return _response.data
