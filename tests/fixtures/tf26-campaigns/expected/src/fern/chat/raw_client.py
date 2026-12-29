

import typing
from json.decoder import JSONDecodeError

from .. import core
from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.unprocessable_entity_error import UnprocessableEntityError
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
from .types.ask_request_client_tools_item import AskRequestClientToolsItem
from .types.message_feedback_request_rating import MessageFeedbackRequestRating
from .types.recommendation_request_locale import RecommendationRequestLocale
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawChatClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def upload_chat_attachment(
        self, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PreparedAttachmentOut]:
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
        HttpResponse[PreparedAttachmentOut]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/chat/attachments",
            method="POST",
            data={},
            files={
                "file": file,
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PreparedAttachmentOut,
                    parse_obj_as(
                        type_=PreparedAttachmentOut,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def list_sessions(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[ChatSessionOut]]:
        """
        This user's conversations, most recent first.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[ChatSessionOut]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/chat/sessions",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ChatSessionOut],
                    parse_obj_as(
                        type_=typing.List[ChatSessionOut],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_chat_session(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ChatSessionDetail]:
        """
        One conversation with all of its turns.

        Parameters
        ----------
        session_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ChatSessionDetail]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/chat/sessions/{encode_path_param(session_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ChatSessionDetail,
                    parse_obj_as(
                        type_=ChatSessionDetail,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def delete_chat_session(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        session_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/chat/sessions/{encode_path_param(session_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def save_message_feedback(
        self,
        session_id: str,
        message_id: str,
        *,
        rating: MessageFeedbackRequestRating,
        note: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[MessageFeedbackOut]:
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
        HttpResponse[MessageFeedbackOut]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/chat/sessions/{encode_path_param(session_id)}/messages/{encode_path_param(message_id)}/feedback",
            method="PUT",
            json={
                "rating": rating,
                "note": note,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MessageFeedbackOut,
                    parse_obj_as(
                        type_=MessageFeedbackOut,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def create_recommendation(
        self,
        session_id: str,
        *,
        locale: typing.Optional[RecommendationRequestLocale] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[RecommendationOut]:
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
        HttpResponse[RecommendationOut]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/chat/sessions/{encode_path_param(session_id)}/recommendation",
            method="POST",
            json={
                "locale": locale,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RecommendationOut,
                    parse_obj_as(
                        type_=RecommendationOut,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_context_level(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ContextLevelOut]:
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
        HttpResponse[ContextLevelOut]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/chat/sessions/{encode_path_param(session_id)}/context",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ContextLevelOut,
                    parse_obj_as(
                        type_=ContextLevelOut,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def compact_session(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CompactionResult]:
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
        HttpResponse[CompactionResult]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/chat/sessions/{encode_path_param(session_id)}/compact",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CompactionResult,
                    parse_obj_as(
                        type_=CompactionResult,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def create_table_metadata(
        self,
        *,
        session_id: str,
        conversation: typing.Sequence[TableMetadataContextMessage],
        table: TableMetadataSnapshot,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[TableMetadataOut]:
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
        HttpResponse[TableMetadataOut]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/chat/table-metadata",
            method="POST",
            json={
                "session_id": session_id,
                "conversation": convert_and_respect_annotation_metadata(
                    object_=conversation, annotation=typing.Sequence[TableMetadataContextMessage], direction="write"
                ),
                "table": convert_and_respect_annotation_metadata(
                    object_=table, annotation=TableMetadataSnapshot, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TableMetadataOut,
                    parse_obj_as(
                        type_=TableMetadataOut,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[StreamEvent]:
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
        HttpResponse[StreamEvent]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/chat/ask",
            method="POST",
            json={
                "question": question,
                "session_id": session_id,
                "regenerate": regenerate,
                "context": convert_and_respect_annotation_metadata(
                    object_=context, annotation=typing.Sequence[AttachedContext], direction="write"
                ),
                "clientTools": client_tools,
                "toolResults": convert_and_respect_annotation_metadata(
                    object_=tool_results, annotation=typing.Sequence[ToolResult], direction="write"
                ),
                "captures": convert_and_respect_annotation_metadata(
                    object_=captures, annotation=typing.Sequence[CapturePayload], direction="write"
                ),
                "attachments": convert_and_respect_annotation_metadata(
                    object_=attachments, annotation=typing.Sequence[PreparedAttachmentRef], direction="write"
                ),
                "think": think,
                "webSearch": web_search,
                "model": model,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    StreamEvent,
                    parse_obj_as(
                        type_=StreamEvent,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawChatClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def upload_chat_attachment(
        self, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PreparedAttachmentOut]:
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
        AsyncHttpResponse[PreparedAttachmentOut]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/chat/attachments",
            method="POST",
            data={},
            files={
                "file": file,
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PreparedAttachmentOut,
                    parse_obj_as(
                        type_=PreparedAttachmentOut,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def list_sessions(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[ChatSessionOut]]:
        """
        This user's conversations, most recent first.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[ChatSessionOut]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/chat/sessions",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ChatSessionOut],
                    parse_obj_as(
                        type_=typing.List[ChatSessionOut],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_chat_session(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ChatSessionDetail]:
        """
        One conversation with all of its turns.

        Parameters
        ----------
        session_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ChatSessionDetail]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/chat/sessions/{encode_path_param(session_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ChatSessionDetail,
                    parse_obj_as(
                        type_=ChatSessionDetail,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def delete_chat_session(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        session_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/chat/sessions/{encode_path_param(session_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def save_message_feedback(
        self,
        session_id: str,
        message_id: str,
        *,
        rating: MessageFeedbackRequestRating,
        note: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[MessageFeedbackOut]:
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
        AsyncHttpResponse[MessageFeedbackOut]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/chat/sessions/{encode_path_param(session_id)}/messages/{encode_path_param(message_id)}/feedback",
            method="PUT",
            json={
                "rating": rating,
                "note": note,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MessageFeedbackOut,
                    parse_obj_as(
                        type_=MessageFeedbackOut,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def create_recommendation(
        self,
        session_id: str,
        *,
        locale: typing.Optional[RecommendationRequestLocale] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[RecommendationOut]:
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
        AsyncHttpResponse[RecommendationOut]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/chat/sessions/{encode_path_param(session_id)}/recommendation",
            method="POST",
            json={
                "locale": locale,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RecommendationOut,
                    parse_obj_as(
                        type_=RecommendationOut,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_context_level(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ContextLevelOut]:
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
        AsyncHttpResponse[ContextLevelOut]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/chat/sessions/{encode_path_param(session_id)}/context",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ContextLevelOut,
                    parse_obj_as(
                        type_=ContextLevelOut,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def compact_session(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CompactionResult]:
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
        AsyncHttpResponse[CompactionResult]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/chat/sessions/{encode_path_param(session_id)}/compact",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CompactionResult,
                    parse_obj_as(
                        type_=CompactionResult,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def create_table_metadata(
        self,
        *,
        session_id: str,
        conversation: typing.Sequence[TableMetadataContextMessage],
        table: TableMetadataSnapshot,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[TableMetadataOut]:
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
        AsyncHttpResponse[TableMetadataOut]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/chat/table-metadata",
            method="POST",
            json={
                "session_id": session_id,
                "conversation": convert_and_respect_annotation_metadata(
                    object_=conversation, annotation=typing.Sequence[TableMetadataContextMessage], direction="write"
                ),
                "table": convert_and_respect_annotation_metadata(
                    object_=table, annotation=TableMetadataSnapshot, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TableMetadataOut,
                    parse_obj_as(
                        type_=TableMetadataOut,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[StreamEvent]:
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
        AsyncHttpResponse[StreamEvent]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/chat/ask",
            method="POST",
            json={
                "question": question,
                "session_id": session_id,
                "regenerate": regenerate,
                "context": convert_and_respect_annotation_metadata(
                    object_=context, annotation=typing.Sequence[AttachedContext], direction="write"
                ),
                "clientTools": client_tools,
                "toolResults": convert_and_respect_annotation_metadata(
                    object_=tool_results, annotation=typing.Sequence[ToolResult], direction="write"
                ),
                "captures": convert_and_respect_annotation_metadata(
                    object_=captures, annotation=typing.Sequence[CapturePayload], direction="write"
                ),
                "attachments": convert_and_respect_annotation_metadata(
                    object_=attachments, annotation=typing.Sequence[PreparedAttachmentRef], direction="write"
                ),
                "think": think,
                "webSearch": web_search,
                "model": model,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    StreamEvent,
                    parse_obj_as(
                        type_=StreamEvent,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
