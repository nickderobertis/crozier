

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.get_messages_response import GetMessagesResponse
from ..types.message import Message
from ..types.message_contact import MessageContact
from .raw_client import AsyncRawMessagesClient, RawMessagesClient


OMIT = typing.cast(typing.Any, ...)


class MessagesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMessagesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMessagesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMessagesClient
        """
        return self._raw_client

    def get_messages(
        self,
        *,
        page: typing.Optional[float] = None,
        limit: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetMessagesResponse:
        """
        List the sent messages with pagination

        Parameters
        ----------
        page : typing.Optional[float]
            page number to fetch

        limit : typing.Optional[float]
            maximum number of elements per page (100 by default)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetMessagesResponse
            List of messages retrieved successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.messages.get_messages()
        """
        _response = self._raw_client.get_messages(page=page, limit=limit, request_options=request_options)
        return _response.data

    def send_and_queue_message_for_delivery(
        self, *, to: MessageContact, from_: str, content: str, request_options: typing.Optional[RequestOptions] = None
    ) -> Message:
        """
        Create and queue a new message for delivery.

        Parameters
        ----------
        to : MessageContact

        from_ : str
            The sender's phone number.

        content : str
            The text content of the message.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Message
            Message created successfully.

        Examples
        --------
        from fern import ContactId, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.messages.send_and_queue_message_for_delivery(
            from_="from",
            content="content",
            to=ContactId(
                id="id",
            ),
        )
        """
        _response = self._raw_client.send_and_queue_message_for_delivery(
            to=to, from_=from_, content=content, request_options=request_options
        )
        return _response.data

    def get_message(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Message:
        """
        Get details of a specific message by ID.

        Parameters
        ----------
        id : str
            ID of the message to retrieve.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Message
            Message retrieved successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.messages.get_message(
            id="id",
        )
        """
        _response = self._raw_client.get_message(id, request_options=request_options)
        return _response.data


class AsyncMessagesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMessagesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMessagesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMessagesClient
        """
        return self._raw_client

    async def get_messages(
        self,
        *,
        page: typing.Optional[float] = None,
        limit: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetMessagesResponse:
        """
        List the sent messages with pagination

        Parameters
        ----------
        page : typing.Optional[float]
            page number to fetch

        limit : typing.Optional[float]
            maximum number of elements per page (100 by default)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetMessagesResponse
            List of messages retrieved successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.messages.get_messages()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_messages(page=page, limit=limit, request_options=request_options)
        return _response.data

    async def send_and_queue_message_for_delivery(
        self, *, to: MessageContact, from_: str, content: str, request_options: typing.Optional[RequestOptions] = None
    ) -> Message:
        """
        Create and queue a new message for delivery.

        Parameters
        ----------
        to : MessageContact

        from_ : str
            The sender's phone number.

        content : str
            The text content of the message.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Message
            Message created successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ContactId

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.messages.send_and_queue_message_for_delivery(
                from_="from",
                content="content",
                to=ContactId(
                    id="id",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.send_and_queue_message_for_delivery(
            to=to, from_=from_, content=content, request_options=request_options
        )
        return _response.data

    async def get_message(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Message:
        """
        Get details of a specific message by ID.

        Parameters
        ----------
        id : str
            ID of the message to retrieve.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Message
            Message retrieved successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.messages.get_message(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_message(id, request_options=request_options)
        return _response.data
