

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.chat import Chat
from ..types.message import Message
from .raw_client import AsyncRawChatClient, RawChatClient
from .types.eighty_f95aa2668fb1ac5ea02e4e625b68cf_response import EightyF95Aa2668Fb1Ac5Ea02E4E625B68CfResponse


OMIT = typing.cast(typing.Any, ...)


class ChatClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawChatClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawChatClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawChatClient
        """
        return self._raw_client

    def _80f95aa2668fb1ac5ea02e4e625b68cf(
        self,
        *,
        chat_id: typing.Optional[int] = OMIT,
        recipient_user_id: typing.Optional[int] = OMIT,
        content: typing.Optional[str] = OMIT,
        parent_message_id: typing.Optional[int] = OMIT,
        task_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EightyF95Aa2668Fb1Ac5Ea02E4E625B68CfResponse:
        """
        Parameters
        ----------
        chat_id : typing.Optional[int]
            ID of the chat to send the message to

        recipient_user_id : typing.Optional[int]
            ID of the user to send the message to

        content : typing.Optional[str]

        parent_message_id : typing.Optional[int]
            ID of the parent message if replying to a message

        task_id : typing.Optional[int]
            ID of the task to attach to the message

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EightyF95Aa2668Fb1Ac5Ea02E4E625B68CfResponse
            Message sent successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.chat._80f95aa2668fb1ac5ea02e4e625b68cf()
        """
        _response = self._raw_client._80f95aa2668fb1ac5ea02e4e625b68cf(
            chat_id=chat_id,
            recipient_user_id=recipient_user_id,
            content=content,
            parent_message_id=parent_message_id,
            task_id=task_id,
            request_options=request_options,
        )
        return _response.data

    def _310b7b56d3eb853433663fab180034c9(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Chat]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Chat]
            List of chats

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.chat._310b7b56d3eb853433663fab180034c9()
        """
        _response = self._raw_client._310b7b56d3eb853433663fab180034c9(request_options=request_options)
        return _response.data

    def a8b985f8d6e25824569e0fe3c276f111(
        self,
        chat_id: int,
        *,
        last_message_id: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Message]:
        """
        Parameters
        ----------
        chat_id : int

        last_message_id : typing.Optional[int]
            ID of the last loaded message

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Message]
            List of messages

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.chat.a8b985f8d6e25824569e0fe3c276f111(
            chat_id=1,
        )
        """
        _response = self._raw_client.a8b985f8d6e25824569e0fe3c276f111(
            chat_id, last_message_id=last_message_id, request_options=request_options
        )
        return _response.data


class AsyncChatClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawChatClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawChatClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawChatClient
        """
        return self._raw_client

    async def _80f95aa2668fb1ac5ea02e4e625b68cf(
        self,
        *,
        chat_id: typing.Optional[int] = OMIT,
        recipient_user_id: typing.Optional[int] = OMIT,
        content: typing.Optional[str] = OMIT,
        parent_message_id: typing.Optional[int] = OMIT,
        task_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EightyF95Aa2668Fb1Ac5Ea02E4E625B68CfResponse:
        """
        Parameters
        ----------
        chat_id : typing.Optional[int]
            ID of the chat to send the message to

        recipient_user_id : typing.Optional[int]
            ID of the user to send the message to

        content : typing.Optional[str]

        parent_message_id : typing.Optional[int]
            ID of the parent message if replying to a message

        task_id : typing.Optional[int]
            ID of the task to attach to the message

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EightyF95Aa2668Fb1Ac5Ea02E4E625B68CfResponse
            Message sent successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.chat._80f95aa2668fb1ac5ea02e4e625b68cf()


        asyncio.run(main())
        """
        _response = await self._raw_client._80f95aa2668fb1ac5ea02e4e625b68cf(
            chat_id=chat_id,
            recipient_user_id=recipient_user_id,
            content=content,
            parent_message_id=parent_message_id,
            task_id=task_id,
            request_options=request_options,
        )
        return _response.data

    async def _310b7b56d3eb853433663fab180034c9(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Chat]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Chat]
            List of chats

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.chat._310b7b56d3eb853433663fab180034c9()


        asyncio.run(main())
        """
        _response = await self._raw_client._310b7b56d3eb853433663fab180034c9(request_options=request_options)
        return _response.data

    async def a8b985f8d6e25824569e0fe3c276f111(
        self,
        chat_id: int,
        *,
        last_message_id: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Message]:
        """
        Parameters
        ----------
        chat_id : int

        last_message_id : typing.Optional[int]
            ID of the last loaded message

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Message]
            List of messages

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.chat.a8b985f8d6e25824569e0fe3c276f111(
                chat_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.a8b985f8d6e25824569e0fe3c276f111(
            chat_id, last_message_id=last_message_id, request_options=request_options
        )
        return _response.data
