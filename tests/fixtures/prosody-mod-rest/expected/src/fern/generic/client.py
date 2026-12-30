

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.kind import Kind
from ..types.stanza import Stanza
from ..types.to import To
from ..types.type import Type
from .raw_client import AsyncRawGenericClient, RawGenericClient


OMIT = typing.cast(typing.Any, ...)


class GenericClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawGenericClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawGenericClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawGenericClient
        """
        return self._raw_client

    def send_stanzas_and_receive_responses_webhooks_work_the_same_way(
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
        client.generic.send_stanzas_and_receive_responses_webhooks_work_the_same_way(
            request=Stanza_Message(
                kind=MessageKind.MESSAGE,
            ),
        )
        """
        _response = self._raw_client.send_stanzas_and_receive_responses_webhooks_work_the_same_way(
            request=request, request_options=request_options
        )
        return _response.data

    def even_more_res_tful_mapping_with_certain_components_in_the_path(
        self,
        kind: Kind,
        type: Type,
        to: To,
        *,
        request: Stanza,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Stanza:
        """
        Parameters
        ----------
        kind : Kind

        type : Type

        to : To

        request : Stanza

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Stanza
            The stanza was sent and returned a response.

        Examples
        --------
        from fern import FernApi, Kind, MessageKind, Stanza_Message, Type

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.generic.even_more_res_tful_mapping_with_certain_components_in_the_path(
            kind=Kind.MESSAGE,
            type=Type.CHAT,
            to="alice@example.com",
            request=Stanza_Message(
                kind=MessageKind.MESSAGE,
            ),
        )
        """
        _response = self._raw_client.even_more_res_tful_mapping_with_certain_components_in_the_path(
            kind, type, to, request=request, request_options=request_options
        )
        return _response.data


class AsyncGenericClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawGenericClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawGenericClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawGenericClient
        """
        return self._raw_client

    async def send_stanzas_and_receive_responses_webhooks_work_the_same_way(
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
            await client.generic.send_stanzas_and_receive_responses_webhooks_work_the_same_way(
                request=Stanza_Message(
                    kind=MessageKind.MESSAGE,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.send_stanzas_and_receive_responses_webhooks_work_the_same_way(
            request=request, request_options=request_options
        )
        return _response.data

    async def even_more_res_tful_mapping_with_certain_components_in_the_path(
        self,
        kind: Kind,
        type: Type,
        to: To,
        *,
        request: Stanza,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Stanza:
        """
        Parameters
        ----------
        kind : Kind

        type : Type

        to : To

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

        from fern import AsyncFernApi, Kind, MessageKind, Stanza_Message, Type

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.generic.even_more_res_tful_mapping_with_certain_components_in_the_path(
                kind=Kind.MESSAGE,
                type=Type.CHAT,
                to="alice@example.com",
                request=Stanza_Message(
                    kind=MessageKind.MESSAGE,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.even_more_res_tful_mapping_with_certain_components_in_the_path(
            kind, type, to, request=request, request_options=request_options
        )
        return _response.data
