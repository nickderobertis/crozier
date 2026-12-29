

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawXmppApiClient, RawXmppApiClient


OMIT = typing.cast(typing.Any, ...)


class XmppApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawXmppApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawXmppApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawXmppApiClient
        """
        return self._raw_client

    def get_file(self, uid: str, filename: str, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        uid : str

        filename : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.xmpp_api.get_file(
            uid="uid",
            filename="filename",
        )
        """
        _response = self._raw_client.get_file(uid, filename, request_options=request_options)
        return _response.data

    def put_file(
        self, uid: str, filename: str, *, request: str, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        uid : str

        filename : str

        request : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.xmpp_api.put_file(
            uid="uid",
            filename="filename",
            request="string",
        )
        """
        _response = self._raw_client.put_file(uid, filename, request=request, request_options=request_options)
        return _response.data


class AsyncXmppApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawXmppApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawXmppApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawXmppApiClient
        """
        return self._raw_client

    async def get_file(
        self, uid: str, filename: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        uid : str

        filename : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.xmpp_api.get_file(
                uid="uid",
                filename="filename",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_file(uid, filename, request_options=request_options)
        return _response.data

    async def put_file(
        self, uid: str, filename: str, *, request: str, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        uid : str

        filename : str

        request : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.xmpp_api.put_file(
                uid="uid",
                filename="filename",
                request="string",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_file(uid, filename, request=request, request_options=request_options)
        return _response.data
