

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.attached_context import AttachedContext
from ..types.capture_payload import CapturePayload
from ..types.chat_session_detail import ChatSessionDetail
from ..types.chat_session_out import ChatSessionOut
from ..types.compaction_result import CompactionResult
from ..types.context_level_out import ContextLevelOut
from ..types.message_feedback_out import MessageFeedbackOut
from ..types.prepared_attachment_out import PreparedAttachmentOut
from ..types.prepared_attachment_ref import PreparedAttachmentRef
from ..types.recommendation_out import RecommendationOut
from ..types.stream_event import StreamEvent
from ..types.table_metadata_context_message import TableMetadataContextMessage
from ..types.table_metadata_out import TableMetadataOut
from ..types.table_metadata_snapshot import TableMetadataSnapshot
from ..types.tool_result import ToolResult
from .raw_client import AsyncRawChatClient, RawChatClient
from .types.ask_request_client_tools_item import AskRequestClientToolsItem
from .types.message_feedback_request_rating import MessageFeedbackRequestRating
from .types.recommendation_request_locale import RecommendationRequestLocale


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

    def upload_chat_attachment(
        self, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> PreparedAttachmentOut:
        """
        Prepare one file without exposing document page images to the browser.

        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PreparedAttachmentOut
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.chat.upload_chat_attachment()
        """
        _response = self._raw_client.upload_chat_attachment(file=file, request_options=request_options)
        return _response.data

    def list_sessions(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[ChatSessionOut]:
        """
        This user's conversations, most recent first.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ChatSessionOut]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.chat.list_sessions()
        """
        _response = self._raw_client.list_sessions(request_options=request_options)
        return _response.data

    def get_chat_session(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ChatSessionDetail:
        """
        One conversation with all of its turns.

        Parameters
        ----------
        session_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ChatSessionDetail
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.chat.get_chat_session(
            session_id="session_id",
        )
        """
        _response = self._raw_client.get_chat_session(session_id, request_options=request_options)
        return _response.data

    def delete_chat_session(self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        session_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.chat.delete_chat_session(
            session_id="session_id",
        )
        """
        _response = self._raw_client.delete_chat_session(session_id, request_options=request_options)
        return _response.data

    def save_message_feedback(
        self,
        session_id: str,
        message_id: str,
        *,
        rating: MessageFeedbackRequestRating,
        note: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MessageFeedbackOut:
        """
        Create or replace this user's feedback on one assistant answer.

        Parameters
        ----------
        session_id : str

        message_id : str

        rating : MessageFeedbackRequestRating

        note : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MessageFeedbackOut
            Successful Response

        Examples
        --------
        from fern.chat import MessageFeedbackRequestRating

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.chat.save_message_feedback(
            session_id="session_id",
            message_id="message_id",
            rating=MessageFeedbackRequestRating.UP,
            note="note",
        )
        """
        _response = self._raw_client.save_message_feedback(
            session_id, message_id, rating=rating, note=note, request_options=request_options
        )
        return _response.data

    def create_recommendation(
        self,
        session_id: str,
        *,
        locale: typing.Optional[RecommendationRequestLocale] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RecommendationOut:
        """
        Generate the next composer message from this conversation's private agent.

        Parameters
        ----------
        session_id : str

        locale : typing.Optional[RecommendationRequestLocale]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RecommendationOut
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.chat.create_recommendation(
            session_id="session_id",
        )
        """
        _response = self._raw_client.create_recommendation(session_id, locale=locale, request_options=request_options)
        return _response.data

    def get_context_level(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ContextLevelOut:
        """
        How full this conversation is, and how far it is from compacting.

        Only the supervisor's thread. Each bank specialist has its own, compacted the
        same way, but they are private working memory rather than the conversation
        and nothing asks after them.

        Parameters
        ----------
        session_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContextLevelOut
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.chat.get_context_level(
            session_id="session_id",
        )
        """
        _response = self._raw_client.get_context_level(session_id, request_options=request_options)
        return _response.data

    def compact_session(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CompactionResult:
        """
        Summarise this conversation now, without waiting for the threshold.

        The stored transcript is untouched: this rewrites the agent's thread, not
        `chat_messages`, so the user keeps every message they can scroll back to
        while the model continues from the summary.

        Parameters
        ----------
        session_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CompactionResult
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.chat.compact_session(
            session_id="session_id",
        )
        """
        _response = self._raw_client.compact_session(session_id, request_options=request_options)
        return _response.data

    def create_table_metadata(
        self,
        *,
        session_id: str,
        conversation: typing.Sequence[TableMetadataContextMessage],
        table: TableMetadataSnapshot,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TableMetadataOut:
        """
        Give one kept table a durable title and future-chat handoff.

        Parameters
        ----------
        session_id : str

        conversation : typing.Sequence[TableMetadataContextMessage]

        table : TableMetadataSnapshot

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TableMetadataOut
            Successful Response

        Examples
        --------
        from fern import (
            FernApi,
            TableMetadataColumn,
            TableMetadataContextMessage,
            TableMetadataContextMessageRole,
            TableMetadataRow,
            TableMetadataSnapshot,
        )

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.chat.create_table_metadata(
            session_id="session_id",
            conversation=[
                TableMetadataContextMessage(
                    role=TableMetadataContextMessageRole.USER,
                    content="content",
                )
            ],
            table=TableMetadataSnapshot(
                columns=[
                    TableMetadataColumn(
                        key="key",
                    )
                ],
                rows=[
                    TableMetadataRow(
                        cells={},
                    )
                ],
            ),
        )
        """
        _response = self._raw_client.create_table_metadata(
            session_id=session_id, conversation=conversation, table=table, request_options=request_options
        )
        return _response.data

    def ask(
        self,
        *,
        question: typing.Optional[str] = OMIT,
        session_id: typing.Optional[str] = OMIT,
        regenerate: typing.Optional[bool] = OMIT,
        context: typing.Optional[typing.Sequence[AttachedContext]] = OMIT,
        client_tools: typing.Optional[typing.Sequence[AskRequestClientToolsItem]] = OMIT,
        tool_results: typing.Optional[typing.Sequence[ToolResult]] = OMIT,
        captures: typing.Optional[typing.Sequence[CapturePayload]] = OMIT,
        attachments: typing.Optional[typing.Sequence[PreparedAttachmentRef]] = OMIT,
        think: typing.Optional[bool] = OMIT,
        web_search: typing.Optional[bool] = OMIT,
        model: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StreamEvent:
        """
        Ask a question. Returns an SSE stream of `StreamEvent` frames.

        `response_model=StreamEvent` is a documentation device -- the endpoint
        returns a stream, not that object. Declaring it is what puts the frame shape
        into the OpenAPI schema, so the frontend's event types are generated like
        everything else instead of being the one hand-written surface in the app.

        Parameters
        ----------
        question : typing.Optional[str]
            Deliberately unbounded. There was a max_length of 4000 here and it was wrong: the UI can attach a whole table, a quoted row, or a page snapshot to a question, and those run to tens of thousands of characters. Capping the field truncates what the agent is asked about, so it answers from part of the data or asks a follow-up the attachment existed to prevent. `ChatMessage.content` is a `Text` column, so nothing narrows downstream either. If a payload ever exceeds the model's window, failing loudly is the safer outcome.

        session_id : typing.Optional[str]

        regenerate : typing.Optional[bool]
            Answer the previous question again instead of asking a new one. The last turn is removed from the transcript *and* from the supervisor's checkpoint before this one runs, so the model is asked once rather than shown the same question twice -- which is what makes a second attempt a second attempt and not a follow-up. Ignored without a `session_id`: there is no earlier turn to drop. The question and every attachment must still be sent, because the turn being replaced is deleted, not replayed.

        context : typing.Optional[typing.Sequence[AttachedContext]]
            Pieces of the UI the user attached: a table, a row, a quote.

        client_tools : typing.Optional[typing.Sequence[AskRequestClientToolsItem]]
            Tools this client can execute. The tool is only offered to the model when the caller says it can run it -- a plain API consumer has no page to look at, and asking it to would strand the exchange waiting for a result that can never come.

        tool_results : typing.Optional[typing.Sequence[ToolResult]]
            Answers to `look_at_page` calls the agent made on a previous pass. Scoped to the exchange that asked for them, which is why they are here and not on `messages`.

        captures : typing.Optional[typing.Sequence[CapturePayload]]
            Screenshots of the page. Passed to the model as image content blocks -- Gemma 4 takes image input, and screen/UI understanding is one of its stated vision capabilities.

        attachments : typing.Optional[typing.Sequence[PreparedAttachmentRef]]
            Opaque ids from POST /api/chat/attachments. The server resolves text or page images only for the authenticated owner and never persists their bytes in the conversation transcript.

        think : typing.Optional[bool]
            Keep the model's chain-of-thought on. Only changes the request for models that reason by default -- `GET /api/models` reports which with `supports_thinking`, and for the rest the flag is discarded downstream rather than silently altering the answer.

        web_search : typing.Optional[bool]
            Permit bank specialists to search and read current public pages on their own bank domains for this turn. The supervisor never receives a direct web tool.

        model : typing.Optional[str]
            A key from `GET /api/models`. Null answers with the configured chat model, which is what every caller that does not care should send.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StreamEvent
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.chat.ask()
        """
        _response = self._raw_client.ask(
            question=question,
            session_id=session_id,
            regenerate=regenerate,
            context=context,
            client_tools=client_tools,
            tool_results=tool_results,
            captures=captures,
            attachments=attachments,
            think=think,
            web_search=web_search,
            model=model,
            request_options=request_options,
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

    async def upload_chat_attachment(
        self, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> PreparedAttachmentOut:
        """
        Prepare one file without exposing document page images to the browser.

        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PreparedAttachmentOut
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.chat.upload_chat_attachment()


        asyncio.run(main())
        """
        _response = await self._raw_client.upload_chat_attachment(file=file, request_options=request_options)
        return _response.data

    async def list_sessions(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ChatSessionOut]:
        """
        This user's conversations, most recent first.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ChatSessionOut]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.chat.list_sessions()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_sessions(request_options=request_options)
        return _response.data

    async def get_chat_session(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ChatSessionDetail:
        """
        One conversation with all of its turns.

        Parameters
        ----------
        session_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ChatSessionDetail
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.chat.get_chat_session(
                session_id="session_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_chat_session(session_id, request_options=request_options)
        return _response.data

    async def delete_chat_session(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        session_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.chat.delete_chat_session(
                session_id="session_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_chat_session(session_id, request_options=request_options)
        return _response.data

    async def save_message_feedback(
        self,
        session_id: str,
        message_id: str,
        *,
        rating: MessageFeedbackRequestRating,
        note: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MessageFeedbackOut:
        """
        Create or replace this user's feedback on one assistant answer.

        Parameters
        ----------
        session_id : str

        message_id : str

        rating : MessageFeedbackRequestRating

        note : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MessageFeedbackOut
            Successful Response

        Examples
        --------
        import asyncio

        from fern.chat import MessageFeedbackRequestRating

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.chat.save_message_feedback(
                session_id="session_id",
                message_id="message_id",
                rating=MessageFeedbackRequestRating.UP,
                note="note",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.save_message_feedback(
            session_id, message_id, rating=rating, note=note, request_options=request_options
        )
        return _response.data

    async def create_recommendation(
        self,
        session_id: str,
        *,
        locale: typing.Optional[RecommendationRequestLocale] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RecommendationOut:
        """
        Generate the next composer message from this conversation's private agent.

        Parameters
        ----------
        session_id : str

        locale : typing.Optional[RecommendationRequestLocale]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RecommendationOut
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.chat.create_recommendation(
                session_id="session_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_recommendation(
            session_id, locale=locale, request_options=request_options
        )
        return _response.data

    async def get_context_level(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ContextLevelOut:
        """
        How full this conversation is, and how far it is from compacting.

        Only the supervisor's thread. Each bank specialist has its own, compacted the
        same way, but they are private working memory rather than the conversation
        and nothing asks after them.

        Parameters
        ----------
        session_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContextLevelOut
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.chat.get_context_level(
                session_id="session_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_context_level(session_id, request_options=request_options)
        return _response.data

    async def compact_session(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CompactionResult:
        """
        Summarise this conversation now, without waiting for the threshold.

        The stored transcript is untouched: this rewrites the agent's thread, not
        `chat_messages`, so the user keeps every message they can scroll back to
        while the model continues from the summary.

        Parameters
        ----------
        session_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CompactionResult
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.chat.compact_session(
                session_id="session_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.compact_session(session_id, request_options=request_options)
        return _response.data

    async def create_table_metadata(
        self,
        *,
        session_id: str,
        conversation: typing.Sequence[TableMetadataContextMessage],
        table: TableMetadataSnapshot,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TableMetadataOut:
        """
        Give one kept table a durable title and future-chat handoff.

        Parameters
        ----------
        session_id : str

        conversation : typing.Sequence[TableMetadataContextMessage]

        table : TableMetadataSnapshot

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TableMetadataOut
            Successful Response

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            TableMetadataColumn,
            TableMetadataContextMessage,
            TableMetadataContextMessageRole,
            TableMetadataRow,
            TableMetadataSnapshot,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.chat.create_table_metadata(
                session_id="session_id",
                conversation=[
                    TableMetadataContextMessage(
                        role=TableMetadataContextMessageRole.USER,
                        content="content",
                    )
                ],
                table=TableMetadataSnapshot(
                    columns=[
                        TableMetadataColumn(
                            key="key",
                        )
                    ],
                    rows=[
                        TableMetadataRow(
                            cells={},
                        )
                    ],
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_table_metadata(
            session_id=session_id, conversation=conversation, table=table, request_options=request_options
        )
        return _response.data

    async def ask(
        self,
        *,
        question: typing.Optional[str] = OMIT,
        session_id: typing.Optional[str] = OMIT,
        regenerate: typing.Optional[bool] = OMIT,
        context: typing.Optional[typing.Sequence[AttachedContext]] = OMIT,
        client_tools: typing.Optional[typing.Sequence[AskRequestClientToolsItem]] = OMIT,
        tool_results: typing.Optional[typing.Sequence[ToolResult]] = OMIT,
        captures: typing.Optional[typing.Sequence[CapturePayload]] = OMIT,
        attachments: typing.Optional[typing.Sequence[PreparedAttachmentRef]] = OMIT,
        think: typing.Optional[bool] = OMIT,
        web_search: typing.Optional[bool] = OMIT,
        model: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StreamEvent:
        """
        Ask a question. Returns an SSE stream of `StreamEvent` frames.

        `response_model=StreamEvent` is a documentation device -- the endpoint
        returns a stream, not that object. Declaring it is what puts the frame shape
        into the OpenAPI schema, so the frontend's event types are generated like
        everything else instead of being the one hand-written surface in the app.

        Parameters
        ----------
        question : typing.Optional[str]
            Deliberately unbounded. There was a max_length of 4000 here and it was wrong: the UI can attach a whole table, a quoted row, or a page snapshot to a question, and those run to tens of thousands of characters. Capping the field truncates what the agent is asked about, so it answers from part of the data or asks a follow-up the attachment existed to prevent. `ChatMessage.content` is a `Text` column, so nothing narrows downstream either. If a payload ever exceeds the model's window, failing loudly is the safer outcome.

        session_id : typing.Optional[str]

        regenerate : typing.Optional[bool]
            Answer the previous question again instead of asking a new one. The last turn is removed from the transcript *and* from the supervisor's checkpoint before this one runs, so the model is asked once rather than shown the same question twice -- which is what makes a second attempt a second attempt and not a follow-up. Ignored without a `session_id`: there is no earlier turn to drop. The question and every attachment must still be sent, because the turn being replaced is deleted, not replayed.

        context : typing.Optional[typing.Sequence[AttachedContext]]
            Pieces of the UI the user attached: a table, a row, a quote.

        client_tools : typing.Optional[typing.Sequence[AskRequestClientToolsItem]]
            Tools this client can execute. The tool is only offered to the model when the caller says it can run it -- a plain API consumer has no page to look at, and asking it to would strand the exchange waiting for a result that can never come.

        tool_results : typing.Optional[typing.Sequence[ToolResult]]
            Answers to `look_at_page` calls the agent made on a previous pass. Scoped to the exchange that asked for them, which is why they are here and not on `messages`.

        captures : typing.Optional[typing.Sequence[CapturePayload]]
            Screenshots of the page. Passed to the model as image content blocks -- Gemma 4 takes image input, and screen/UI understanding is one of its stated vision capabilities.

        attachments : typing.Optional[typing.Sequence[PreparedAttachmentRef]]
            Opaque ids from POST /api/chat/attachments. The server resolves text or page images only for the authenticated owner and never persists their bytes in the conversation transcript.

        think : typing.Optional[bool]
            Keep the model's chain-of-thought on. Only changes the request for models that reason by default -- `GET /api/models` reports which with `supports_thinking`, and for the rest the flag is discarded downstream rather than silently altering the answer.

        web_search : typing.Optional[bool]
            Permit bank specialists to search and read current public pages on their own bank domains for this turn. The supervisor never receives a direct web tool.

        model : typing.Optional[str]
            A key from `GET /api/models`. Null answers with the configured chat model, which is what every caller that does not care should send.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StreamEvent
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.chat.ask()


        asyncio.run(main())
        """
        _response = await self._raw_client.ask(
            question=question,
            session_id=session_id,
            regenerate=regenerate,
            context=context,
            client_tools=client_tools,
            tool_results=tool_results,
            captures=captures,
            attachments=attachments,
            think=think,
            web_search=web_search,
            model=model,
            request_options=request_options,
        )
        return _response.data
