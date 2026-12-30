

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.stanza import Stanza
from .raw_client import AsyncRawDebugClient, RawDebugClient


OMIT = typing.cast(typing.Any, ...)


class DebugClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDebugClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDebugClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDebugClient
        """
        return self._raw_client

    def build_as_stanza_and_return_it_for_inspection(
        self, *, request: Stanza, request_options: typing.Optional[RequestOptions] = None
    ) -> Stanza:
        """
        Parameters
        ----------
        request : Stanza

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Stanza
            The stanza was sent and returned a response.

        Examples
        --------
        from fern import FernApi, MessageKind, Stanza_Message

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.debug.build_as_stanza_and_return_it_for_inspection(
            request=Stanza_Message(
                kind=MessageKind.MESSAGE,
            ),
        )
        """
        _response = self._raw_client.build_as_stanza_and_return_it_for_inspection(
            request=request, request_options=request_options
        )
        return _response.data


class AsyncDebugClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDebugClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDebugClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDebugClient
        """
        return self._raw_client

    async def build_as_stanza_and_return_it_for_inspection(
        self, *, request: Stanza, request_options: typing.Optional[RequestOptions] = None
    ) -> Stanza:
        """
        Parameters
        ----------
        request : Stanza

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Stanza
            The stanza was sent and returned a response.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, MessageKind, Stanza_Message

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.debug.build_as_stanza_and_return_it_for_inspection(
                request=Stanza_Message(
                    kind=MessageKind.MESSAGE,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.build_as_stanza_and_return_it_for_inspection(
            request=request, request_options=request_options
        )
        return _response.data
