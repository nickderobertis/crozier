

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.session_info import SessionInfo
from .raw_client import AsyncRawSessionClient, RawSessionClient


OMIT = typing.cast(typing.Any, ...)


class SessionClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSessionClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSessionClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSessionClient
        """
        return self._raw_client

    def session_info(self, *, request_options: typing.Optional[RequestOptions] = None) -> SessionInfo:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SessionInfo
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.session.session_info()
        """
        _response = self._raw_client.session_info(request_options=request_options)
        return _response.data

    def session_bootstrap(self, *, token: str, request_options: typing.Optional[RequestOptions] = None) -> SessionInfo:
        """
        Parameters
        ----------
        token : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SessionInfo
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.session.session_bootstrap(
            token="token",
        )
        """
        _response = self._raw_client.session_bootstrap(token=token, request_options=request_options)
        return _response.data


class AsyncSessionClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSessionClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSessionClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSessionClient
        """
        return self._raw_client

    async def session_info(self, *, request_options: typing.Optional[RequestOptions] = None) -> SessionInfo:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SessionInfo
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.session.session_info()


        asyncio.run(main())
        """
        _response = await self._raw_client.session_info(request_options=request_options)
        return _response.data

    async def session_bootstrap(
        self, *, token: str, request_options: typing.Optional[RequestOptions] = None
    ) -> SessionInfo:
        """
        Parameters
        ----------
        token : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SessionInfo
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.session.session_bootstrap(
                token="token",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.session_bootstrap(token=token, request_options=request_options)
        return _response.data
