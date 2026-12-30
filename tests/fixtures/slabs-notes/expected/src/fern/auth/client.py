

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.success import Success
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

    def first_time_password_setup(
        self, *, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> Success:
        """
        Creates the single user account. Only works once — returns 400 if already set up.

        Parameters
        ----------
        password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Success
            Account created, session cookie set

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.auth.first_time_password_setup(
            password="password",
        )
        """
        _response = self._raw_client.first_time_password_setup(password=password, request_options=request_options)
        return _response.data

    def log_in(self, *, password: str, request_options: typing.Optional[RequestOptions] = None) -> Success:
        """
        Parameters
        ----------
        password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Success
            Logged in, session cookie set

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.auth.log_in(
            password="password",
        )
        """
        _response = self._raw_client.log_in(password=password, request_options=request_options)
        return _response.data

    def log_out(self, *, request_options: typing.Optional[RequestOptions] = None) -> Success:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Success
            Session cleared

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.auth.log_out()
        """
        _response = self._raw_client.log_out(request_options=request_options)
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

    async def first_time_password_setup(
        self, *, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> Success:
        """
        Creates the single user account. Only works once — returns 400 if already set up.

        Parameters
        ----------
        password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Success
            Account created, session cookie set

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.auth.first_time_password_setup(
                password="password",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.first_time_password_setup(password=password, request_options=request_options)
        return _response.data

    async def log_in(self, *, password: str, request_options: typing.Optional[RequestOptions] = None) -> Success:
        """
        Parameters
        ----------
        password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Success
            Logged in, session cookie set

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.auth.log_in(
                password="password",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.log_in(password=password, request_options=request_options)
        return _response.data

    async def log_out(self, *, request_options: typing.Optional[RequestOptions] = None) -> Success:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Success
            Session cleared

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.auth.log_out()


        asyncio.run(main())
        """
        _response = await self._raw_client.log_out(request_options=request_options)
        return _response.data
