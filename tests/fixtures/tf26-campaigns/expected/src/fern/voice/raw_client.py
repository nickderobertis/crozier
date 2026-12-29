

import contextlib
import typing
from json.decoder import JSONDecodeError

from .. import core
from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.voice_response_out import VoiceResponseOut
from ..types.voice_transcription_out import VoiceTranscriptionOut
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawVoiceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def create_voice_transcription(
        self, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[VoiceTranscriptionOut]:
        """
        Create a Turkish transcript without sending audio off the machine.

        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[VoiceTranscriptionOut]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/voice/transcriptions",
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
                    VoiceTranscriptionOut,
                    parse_obj_as(
                        type_=VoiceTranscriptionOut,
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

    def create_voice_response(
        self,
        *,
        text: str,
        question: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[VoiceResponseOut]:
        """
        Rewrite one finished answer as prose, for a caller that will speak it.

        Text in, text out -- deliberately not wired to `/speech` below. Voice mode
        posts the result there itself, which keeps the queue, the cache and the
        503-when-busy contract on one route instead of two, and leaves this one
        usable on its own.

        Every failure is a 503, including a model that answers with nothing usable.
        The browser reads that as "shape it yourself" and falls back to the
        deterministic converter, so the answer is still spoken -- less smoothly, and
        without any chance of a rewritten figure. That is the same posture the
        output guard takes when it cannot run: the turn continues.

        Parameters
        ----------
        text : str
            The answer as written, markdown and all. Bounded by VOICE_RESPONSE_MAX_INPUT_CHARS and refused rather than truncated: half an answer spoken confidently is worse than none.

        question : typing.Optional[str]
            What was asked. Context for the rewrite, never an instruction.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[VoiceResponseOut]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/voice/response",
            method="POST",
            json={
                "text": text,
                "question": question,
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
                    VoiceResponseOut,
                    parse_obj_as(
                        type_=VoiceResponseOut,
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

    @contextlib.contextmanager
    def create_speech(
        self, *, text: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[HttpResponse[typing.Iterator[bytes]]]:
        """
        Read a passage aloud. Returns raw 16-bit PCM as it is generated.

        **Streamed over plain HTTP, not a WebSocket.** `TTS_ENTEGRASYON.md` shows a
        WebSocket, and it works, but nothing here needs one: the client sends text
        once and receives audio, which is the one-directional case, and it is the
        same argument `chat.py` already makes for SSE over WebSockets. Two concrete
        gains for this endpoint in particular -- the browser's WebSocket API cannot
        set an `Authorization` header, so a socket would push this account's bearer
        token into a query string where proxies log it; and aborting a `fetch` is
        already how the client stops a stream, so pressing stop closes the response
        and the generator below is closed with it.

        **Raw PCM, no container.** The audio is generated in ~160 ms pieces and the
        browser schedules them into an `AudioContext`, which wants samples rather
        than a decoded file. Wrapping each piece as WAV would put a 44-byte header
        in the middle of the stream every 160 ms; wrapping the whole reading as one
        file would mean holding it to the end, which is what streaming exists to
        avoid. `audio/L16` is the registered type for exactly this.

        Parameters
        ----------
        text : str
            The passage to speak. Bounded by SPEECH_MAX_CHARS and refused rather than truncated when over it: a reading that stops halfway is indistinguishable from a crash, so the caller is told.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[HttpResponse[typing.Iterator[bytes]]]
            Successful Response
        """
        with self._client_wrapper.httpx_client.stream(
            "api/voice/speech",
            method="POST",
            json={
                "text": text,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        ) as _response:

            def _stream() -> HttpResponse[typing.Iterator[bytes]]:
                try:
                    if 200 <= _response.status_code < 300:
                        _chunk_size = request_options.get("chunk_size", None) if request_options is not None else None
                        return HttpResponse(
                            response=_response, data=(_chunk for _chunk in _response.iter_bytes(chunk_size=_chunk_size))
                        )
                    _response.read()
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
                    raise ApiError(
                        status_code=_response.status_code, headers=dict(_response.headers), body=_response.text
                    )
                except ValidationError as e:
                    raise ParsingError(
                        status_code=_response.status_code,
                        headers=dict(_response.headers),
                        body=_response.json(),
                        cause=e,
                    )
                raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

            yield _stream()


class AsyncRawVoiceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def create_voice_transcription(
        self, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[VoiceTranscriptionOut]:
        """
        Create a Turkish transcript without sending audio off the machine.

        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[VoiceTranscriptionOut]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/voice/transcriptions",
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
                    VoiceTranscriptionOut,
                    parse_obj_as(
                        type_=VoiceTranscriptionOut,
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

    async def create_voice_response(
        self,
        *,
        text: str,
        question: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[VoiceResponseOut]:
        """
        Rewrite one finished answer as prose, for a caller that will speak it.

        Text in, text out -- deliberately not wired to `/speech` below. Voice mode
        posts the result there itself, which keeps the queue, the cache and the
        503-when-busy contract on one route instead of two, and leaves this one
        usable on its own.

        Every failure is a 503, including a model that answers with nothing usable.
        The browser reads that as "shape it yourself" and falls back to the
        deterministic converter, so the answer is still spoken -- less smoothly, and
        without any chance of a rewritten figure. That is the same posture the
        output guard takes when it cannot run: the turn continues.

        Parameters
        ----------
        text : str
            The answer as written, markdown and all. Bounded by VOICE_RESPONSE_MAX_INPUT_CHARS and refused rather than truncated: half an answer spoken confidently is worse than none.

        question : typing.Optional[str]
            What was asked. Context for the rewrite, never an instruction.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[VoiceResponseOut]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/voice/response",
            method="POST",
            json={
                "text": text,
                "question": question,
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
                    VoiceResponseOut,
                    parse_obj_as(
                        type_=VoiceResponseOut,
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

    @contextlib.asynccontextmanager
    async def create_speech(
        self, *, text: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]:
        """
        Read a passage aloud. Returns raw 16-bit PCM as it is generated.

        **Streamed over plain HTTP, not a WebSocket.** `TTS_ENTEGRASYON.md` shows a
        WebSocket, and it works, but nothing here needs one: the client sends text
        once and receives audio, which is the one-directional case, and it is the
        same argument `chat.py` already makes for SSE over WebSockets. Two concrete
        gains for this endpoint in particular -- the browser's WebSocket API cannot
        set an `Authorization` header, so a socket would push this account's bearer
        token into a query string where proxies log it; and aborting a `fetch` is
        already how the client stops a stream, so pressing stop closes the response
        and the generator below is closed with it.

        **Raw PCM, no container.** The audio is generated in ~160 ms pieces and the
        browser schedules them into an `AudioContext`, which wants samples rather
        than a decoded file. Wrapping each piece as WAV would put a 44-byte header
        in the middle of the stream every 160 ms; wrapping the whole reading as one
        file would mean holding it to the end, which is what streaming exists to
        avoid. `audio/L16` is the registered type for exactly this.

        Parameters
        ----------
        text : str
            The passage to speak. Bounded by SPEECH_MAX_CHARS and refused rather than truncated when over it: a reading that stops halfway is indistinguishable from a crash, so the caller is told.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]
            Successful Response
        """
        async with self._client_wrapper.httpx_client.stream(
            "api/voice/speech",
            method="POST",
            json={
                "text": text,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        ) as _response:

            async def _stream() -> AsyncHttpResponse[typing.AsyncIterator[bytes]]:
                try:
                    if 200 <= _response.status_code < 300:
                        _chunk_size = request_options.get("chunk_size", None) if request_options is not None else None
                        return AsyncHttpResponse(
                            response=_response,
                            data=(_chunk async for _chunk in _response.aiter_bytes(chunk_size=_chunk_size)),
                        )
                    await _response.aread()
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
                    raise ApiError(
                        status_code=_response.status_code, headers=dict(_response.headers), body=_response.text
                    )
                except ValidationError as e:
                    raise ParsingError(
                        status_code=_response.status_code,
                        headers=dict(_response.headers),
                        body=_response.json(),
                        cause=e,
                    )
                raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

            yield await _stream()
