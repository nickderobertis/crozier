

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.voice_response_out import VoiceResponseOut
from ..types.voice_transcription_out import VoiceTranscriptionOut
from .raw_client import AsyncRawVoiceClient, RawVoiceClient


OMIT = typing.cast(typing.Any, ...)


class VoiceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawVoiceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawVoiceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawVoiceClient
        """
        return self._raw_client

    def create_voice_transcription(
        self, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> VoiceTranscriptionOut:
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
        VoiceTranscriptionOut
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.voice.create_voice_transcription()
        """
        _response = self._raw_client.create_voice_transcription(file=file, request_options=request_options)
        return _response.data

    def create_voice_response(
        self,
        *,
        text: str,
        question: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VoiceResponseOut:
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
        VoiceResponseOut
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.voice.create_voice_response(
            text="text",
        )
        """
        _response = self._raw_client.create_voice_response(
            text=text, question=question, request_options=request_options
        )
        return _response.data

    def create_speech(
        self, *, text: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[bytes]:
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
        typing.Iterator[bytes]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.voice.create_speech(
            text="x",
        )
        """
        with self._raw_client.create_speech(text=text, request_options=request_options) as r:
            yield from r.data


class AsyncVoiceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawVoiceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawVoiceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawVoiceClient
        """
        return self._raw_client

    async def create_voice_transcription(
        self, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> VoiceTranscriptionOut:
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
        VoiceTranscriptionOut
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
            await client.voice.create_voice_transcription()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_voice_transcription(file=file, request_options=request_options)
        return _response.data

    async def create_voice_response(
        self,
        *,
        text: str,
        question: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VoiceResponseOut:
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
        VoiceResponseOut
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
            await client.voice.create_voice_response(
                text="text",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_voice_response(
            text=text, question=question, request_options=request_options
        )
        return _response.data

    async def create_speech(
        self, *, text: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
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
        typing.AsyncIterator[bytes]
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
            await client.voice.create_speech(
                text="x",
            )


        asyncio.run(main())
        """
        async with self._raw_client.create_speech(text=text, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk
