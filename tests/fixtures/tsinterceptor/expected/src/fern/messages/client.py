

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.message_response import MessageResponse
from .raw_client import AsyncRawMessagesClient, RawMessagesClient
from .types.get_messages_request_origin import GetMessagesRequestOrigin
from .types.get_messages_request_sort import GetMessagesRequestSort
from .types.get_messages_response import GetMessagesResponse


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

    def list_messages(
        self,
        *,
        sort: typing.Optional[GetMessagesRequestSort] = None,
        cursor: typing.Optional[int] = None,
        origin: typing.Optional[GetMessagesRequestOrigin] = None,
        user_id: typing.Optional[str] = None,
        source: typing.Optional[str] = None,
        payload_source: typing.Optional[str] = None,
        payload_method: typing.Optional[str] = None,
        payload_tool_name: typing.Optional[str] = None,
        payload_message_id: typing.Optional[str] = None,
        interceptor_id: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetMessagesResponse:
        """
        Parameters
        ----------
        sort : typing.Optional[GetMessagesRequestSort]

        cursor : typing.Optional[int]

        origin : typing.Optional[GetMessagesRequestOrigin]

        user_id : typing.Optional[str]

        source : typing.Optional[str]

        payload_source : typing.Optional[str]

        payload_method : typing.Optional[str]

        payload_tool_name : typing.Optional[str]

        payload_message_id : typing.Optional[str]

        interceptor_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetMessagesResponse
            Messages and pagination

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.messages.list_messages()
        """
        _response = self._raw_client.list_messages(
            sort=sort,
            cursor=cursor,
            origin=origin,
            user_id=user_id,
            source=source,
            payload_source=payload_source,
            payload_method=payload_method,
            payload_tool_name=payload_tool_name,
            payload_message_id=payload_message_id,
            interceptor_id=interceptor_id,
            request_options=request_options,
        )
        return _response.data

    def get_message_by_id(
        self, message_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MessageResponse:
        """
        Parameters
        ----------
        message_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MessageResponse
            Message detail

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.messages.get_message_by_id(
            message_id=1,
        )
        """
        _response = self._raw_client.get_message_by_id(message_id, request_options=request_options)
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

    async def list_messages(
        self,
        *,
        sort: typing.Optional[GetMessagesRequestSort] = None,
        cursor: typing.Optional[int] = None,
        origin: typing.Optional[GetMessagesRequestOrigin] = None,
        user_id: typing.Optional[str] = None,
        source: typing.Optional[str] = None,
        payload_source: typing.Optional[str] = None,
        payload_method: typing.Optional[str] = None,
        payload_tool_name: typing.Optional[str] = None,
        payload_message_id: typing.Optional[str] = None,
        interceptor_id: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetMessagesResponse:
        """
        Parameters
        ----------
        sort : typing.Optional[GetMessagesRequestSort]

        cursor : typing.Optional[int]

        origin : typing.Optional[GetMessagesRequestOrigin]

        user_id : typing.Optional[str]

        source : typing.Optional[str]

        payload_source : typing.Optional[str]

        payload_method : typing.Optional[str]

        payload_tool_name : typing.Optional[str]

        payload_message_id : typing.Optional[str]

        interceptor_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetMessagesResponse
            Messages and pagination

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.messages.list_messages()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_messages(
            sort=sort,
            cursor=cursor,
            origin=origin,
            user_id=user_id,
            source=source,
            payload_source=payload_source,
            payload_method=payload_method,
            payload_tool_name=payload_tool_name,
            payload_message_id=payload_message_id,
            interceptor_id=interceptor_id,
            request_options=request_options,
        )
        return _response.data

    async def get_message_by_id(
        self, message_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MessageResponse:
        """
        Parameters
        ----------
        message_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MessageResponse
            Message detail

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.messages.get_message_by_id(
                message_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_message_by_id(message_id, request_options=request_options)
        return _response.data
