

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.ai_gateway_conversation_list_response import AiGatewayConversationListResponse
from ..types.ai_gateway_conversation_response import AiGatewayConversationResponse
from ..types.ai_gateway_message_list_response import AiGatewayMessageListResponse
from .raw_client import AsyncRawAiGatewayConversationsClient, RawAiGatewayConversationsClient


class AiGatewayConversationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAiGatewayConversationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAiGatewayConversationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAiGatewayConversationsClient
        """
        return self._raw_client

    def ankole_web_ai_gateway_conversation_controller_show(
        self, conversation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AiGatewayConversationResponse:
        """
        Parameters
        ----------
        conversation_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiGatewayConversationResponse
            Conversation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.ai_gateway_conversations.ankole_web_ai_gateway_conversation_controller_show(
            conversation_id="conversation_id",
        )
        """
        _response = self._raw_client.ankole_web_ai_gateway_conversation_controller_show(
            conversation_id, request_options=request_options
        )
        return _response.data

    def ankole_web_ai_gateway_conversation_controller_index(
        self,
        *,
        subject: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        q: typing.Optional[str] = None,
        active: typing.Optional[bool] = None,
        min_messages: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AiGatewayConversationListResponse:
        """
        Parameters
        ----------
        subject : typing.Optional[str]


        key : typing.Optional[str]


        q : typing.Optional[str]
            Matches an exact subject UID, a conversation-key fragment, or a fragment of a channel or DM peer name.

        active : typing.Optional[bool]


        min_messages : typing.Optional[int]


        cursor : typing.Optional[str]


        limit : typing.Optional[int]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiGatewayConversationListResponse
            Conversations

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.ai_gateway_conversations.ankole_web_ai_gateway_conversation_controller_index()
        """
        _response = self._raw_client.ankole_web_ai_gateway_conversation_controller_index(
            subject=subject,
            key=key,
            q=q,
            active=active,
            min_messages=min_messages,
            cursor=cursor,
            limit=limit,
            request_options=request_options,
        )
        return _response.data

    def ankole_web_ai_gateway_conversation_controller_messages(
        self,
        conversation_id: str,
        *,
        cursor: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AiGatewayMessageListResponse:
        """
        Parameters
        ----------
        conversation_id : str


        cursor : typing.Optional[str]


        limit : typing.Optional[int]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiGatewayMessageListResponse
            Messages

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.ai_gateway_conversations.ankole_web_ai_gateway_conversation_controller_messages(
            conversation_id="conversation_id",
        )
        """
        _response = self._raw_client.ankole_web_ai_gateway_conversation_controller_messages(
            conversation_id, cursor=cursor, limit=limit, request_options=request_options
        )
        return _response.data


class AsyncAiGatewayConversationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAiGatewayConversationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAiGatewayConversationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAiGatewayConversationsClient
        """
        return self._raw_client

    async def ankole_web_ai_gateway_conversation_controller_show(
        self, conversation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AiGatewayConversationResponse:
        """
        Parameters
        ----------
        conversation_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiGatewayConversationResponse
            Conversation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ai_gateway_conversations.ankole_web_ai_gateway_conversation_controller_show(
                conversation_id="conversation_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_ai_gateway_conversation_controller_show(
            conversation_id, request_options=request_options
        )
        return _response.data

    async def ankole_web_ai_gateway_conversation_controller_index(
        self,
        *,
        subject: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        q: typing.Optional[str] = None,
        active: typing.Optional[bool] = None,
        min_messages: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AiGatewayConversationListResponse:
        """
        Parameters
        ----------
        subject : typing.Optional[str]


        key : typing.Optional[str]


        q : typing.Optional[str]
            Matches an exact subject UID, a conversation-key fragment, or a fragment of a channel or DM peer name.

        active : typing.Optional[bool]


        min_messages : typing.Optional[int]


        cursor : typing.Optional[str]


        limit : typing.Optional[int]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiGatewayConversationListResponse
            Conversations

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ai_gateway_conversations.ankole_web_ai_gateway_conversation_controller_index()


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_ai_gateway_conversation_controller_index(
            subject=subject,
            key=key,
            q=q,
            active=active,
            min_messages=min_messages,
            cursor=cursor,
            limit=limit,
            request_options=request_options,
        )
        return _response.data

    async def ankole_web_ai_gateway_conversation_controller_messages(
        self,
        conversation_id: str,
        *,
        cursor: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AiGatewayMessageListResponse:
        """
        Parameters
        ----------
        conversation_id : str


        cursor : typing.Optional[str]


        limit : typing.Optional[int]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiGatewayMessageListResponse
            Messages

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ai_gateway_conversations.ankole_web_ai_gateway_conversation_controller_messages(
                conversation_id="conversation_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_ai_gateway_conversation_controller_messages(
            conversation_id, cursor=cursor, limit=limit, request_options=request_options
        )
        return _response.data
