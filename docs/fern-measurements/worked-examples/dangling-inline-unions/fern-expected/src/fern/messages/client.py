

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.message import Message
from ..types.message_attachment import MessageAttachment
from ..types.message_content import MessageContent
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

    def send_message(
        self,
        *,
        role: str,
        content: typing.Optional[MessageContent] = OMIT,
        attachment: typing.Optional[MessageAttachment] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Message:
        """
        Parameters
        ----------
        role : str

        content : typing.Optional[MessageContent]

        attachment : typing.Optional[MessageAttachment]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Message
            echoed

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.messages.send_message(
            role="role",
        )
        """
        _response = self._raw_client.send_message(
            role=role, content=content, attachment=attachment, request_options=request_options
        )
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

    async def send_message(
        self,
        *,
        role: str,
        content: typing.Optional[MessageContent] = OMIT,
        attachment: typing.Optional[MessageAttachment] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Message:
        """
        Parameters
        ----------
        role : str

        content : typing.Optional[MessageContent]

        attachment : typing.Optional[MessageAttachment]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Message
            echoed

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.messages.send_message(
                role="role",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.send_message(
            role=role, content=content, attachment=attachment, request_options=request_options
        )
        return _response.data
