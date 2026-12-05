

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.realtime_session_create_request_input_audio_format import RealtimeSessionCreateRequestInputAudioFormat
from ..types.realtime_session_create_request_input_audio_transcription import (
    RealtimeSessionCreateRequestInputAudioTranscription,
)
from ..types.realtime_session_create_request_max_response_output_tokens import (
    RealtimeSessionCreateRequestMaxResponseOutputTokens,
)
from ..types.realtime_session_create_request_model import RealtimeSessionCreateRequestModel
from ..types.realtime_session_create_request_output_audio_format import RealtimeSessionCreateRequestOutputAudioFormat
from ..types.realtime_session_create_request_tools_item import RealtimeSessionCreateRequestToolsItem
from ..types.realtime_session_create_request_turn_detection import RealtimeSessionCreateRequestTurnDetection
from ..types.realtime_session_create_request_voice import RealtimeSessionCreateRequestVoice
from ..types.realtime_session_create_response import RealtimeSessionCreateResponse
from .raw_client import AsyncRawRealtimeClient, RawRealtimeClient


OMIT = typing.cast(typing.Any, ...)


class RealtimeClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawRealtimeClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawRealtimeClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawRealtimeClient
        """
        return self._raw_client

    def create_realtime_session(
        self,
        *,
        modalities: typing.Optional[typing.Any] = OMIT,
        model: typing.Optional[RealtimeSessionCreateRequestModel] = OMIT,
        instructions: typing.Optional[str] = OMIT,
        voice: typing.Optional[RealtimeSessionCreateRequestVoice] = OMIT,
        input_audio_format: typing.Optional[RealtimeSessionCreateRequestInputAudioFormat] = OMIT,
        output_audio_format: typing.Optional[RealtimeSessionCreateRequestOutputAudioFormat] = OMIT,
        input_audio_transcription: typing.Optional[RealtimeSessionCreateRequestInputAudioTranscription] = OMIT,
        turn_detection: typing.Optional[RealtimeSessionCreateRequestTurnDetection] = OMIT,
        tools: typing.Optional[typing.Sequence[RealtimeSessionCreateRequestToolsItem]] = OMIT,
        tool_choice: typing.Optional[str] = OMIT,
        temperature: typing.Optional[float] = OMIT,
        max_response_output_tokens: typing.Optional[RealtimeSessionCreateRequestMaxResponseOutputTokens] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RealtimeSessionCreateResponse:
        """
        Parameters
        ----------
        modalities : typing.Optional[typing.Any]
            The set of modalities the model can respond with. To disable audio,
            set this to ["text"].

        model : typing.Optional[RealtimeSessionCreateRequestModel]
            The Realtime model used for this session.

        instructions : typing.Optional[str]
            The default system instructions (i.e. system message) prepended to model
            calls. This field allows the client to guide the model on desired
            responses. The model can be instructed on response content and format,
            (e.g. "be extremely succinct", "act friendly", "here are examples of good
            responses") and on audio behavior (e.g. "talk quickly", "inject emotion
            into your voice", "laugh frequently"). The instructions are not guaranteed
            to be followed by the model, but they provide guidance to the model on the
            desired behavior.

            Note that the server sets default instructions which will be used if this
            field is not set and are visible in the `session.created` event at the
            start of the session.

        voice : typing.Optional[RealtimeSessionCreateRequestVoice]
            The voice the model uses to respond. Voice cannot be changed during the
            session once the model has responded with audio at least once. Current
            voice options are `alloy`, `ash`, `ballad`, `coral`, `echo` `sage`,
            `shimmer` and `verse`.

        input_audio_format : typing.Optional[RealtimeSessionCreateRequestInputAudioFormat]
            The format of input audio. Options are `pcm16`, `g711_ulaw`, or `g711_alaw`.
            For `pcm16`, input audio must be 16-bit PCM at a 24kHz sample rate,
            single channel (mono), and little-endian byte order.

        output_audio_format : typing.Optional[RealtimeSessionCreateRequestOutputAudioFormat]
            The format of output audio. Options are `pcm16`, `g711_ulaw`, or `g711_alaw`.
            For `pcm16`, output audio is sampled at a rate of 24kHz.

        input_audio_transcription : typing.Optional[RealtimeSessionCreateRequestInputAudioTranscription]
            Configuration for input audio transcription, defaults to off and can be  set to `null` to turn off once on. Input audio transcription is not native to the model, since the model consumes audio directly. Transcription runs  asynchronously through [OpenAI Whisper transcription](https://platform.openai.com/docs/api-reference/audio/createTranscription) and should be treated as rough guidance rather than the representation understood by the model. The client can optionally set the language and prompt for transcription, these fields will be passed to the Whisper API.

        turn_detection : typing.Optional[RealtimeSessionCreateRequestTurnDetection]
            Configuration for turn detection. Can be set to `null` to turn off. Server
            VAD means that the model will detect the start and end of speech based on
            audio volume and respond at the end of user speech.

        tools : typing.Optional[typing.Sequence[RealtimeSessionCreateRequestToolsItem]]
            Tools (functions) available to the model.

        tool_choice : typing.Optional[str]
            How the model chooses tools. Options are `auto`, `none`, `required`, or
            specify a function.

        temperature : typing.Optional[float]
            Sampling temperature for the model, limited to [0.6, 1.2]. Defaults to 0.8.

        max_response_output_tokens : typing.Optional[RealtimeSessionCreateRequestMaxResponseOutputTokens]
            Maximum number of output tokens for a single assistant response,
            inclusive of tool calls. Provide an integer between 1 and 4096 to
            limit output tokens, or `inf` for the maximum available tokens for a
            given model. Defaults to `inf`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RealtimeSessionCreateResponse
            Session created successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.realtime.create_realtime_session()
        """
        _response = self._raw_client.create_realtime_session(
            modalities=modalities,
            model=model,
            instructions=instructions,
            voice=voice,
            input_audio_format=input_audio_format,
            output_audio_format=output_audio_format,
            input_audio_transcription=input_audio_transcription,
            turn_detection=turn_detection,
            tools=tools,
            tool_choice=tool_choice,
            temperature=temperature,
            max_response_output_tokens=max_response_output_tokens,
            request_options=request_options,
        )
        return _response.data


class AsyncRealtimeClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawRealtimeClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawRealtimeClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawRealtimeClient
        """
        return self._raw_client

    async def create_realtime_session(
        self,
        *,
        modalities: typing.Optional[typing.Any] = OMIT,
        model: typing.Optional[RealtimeSessionCreateRequestModel] = OMIT,
        instructions: typing.Optional[str] = OMIT,
        voice: typing.Optional[RealtimeSessionCreateRequestVoice] = OMIT,
        input_audio_format: typing.Optional[RealtimeSessionCreateRequestInputAudioFormat] = OMIT,
        output_audio_format: typing.Optional[RealtimeSessionCreateRequestOutputAudioFormat] = OMIT,
        input_audio_transcription: typing.Optional[RealtimeSessionCreateRequestInputAudioTranscription] = OMIT,
        turn_detection: typing.Optional[RealtimeSessionCreateRequestTurnDetection] = OMIT,
        tools: typing.Optional[typing.Sequence[RealtimeSessionCreateRequestToolsItem]] = OMIT,
        tool_choice: typing.Optional[str] = OMIT,
        temperature: typing.Optional[float] = OMIT,
        max_response_output_tokens: typing.Optional[RealtimeSessionCreateRequestMaxResponseOutputTokens] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RealtimeSessionCreateResponse:
        """
        Parameters
        ----------
        modalities : typing.Optional[typing.Any]
            The set of modalities the model can respond with. To disable audio,
            set this to ["text"].

        model : typing.Optional[RealtimeSessionCreateRequestModel]
            The Realtime model used for this session.

        instructions : typing.Optional[str]
            The default system instructions (i.e. system message) prepended to model
            calls. This field allows the client to guide the model on desired
            responses. The model can be instructed on response content and format,
            (e.g. "be extremely succinct", "act friendly", "here are examples of good
            responses") and on audio behavior (e.g. "talk quickly", "inject emotion
            into your voice", "laugh frequently"). The instructions are not guaranteed
            to be followed by the model, but they provide guidance to the model on the
            desired behavior.

            Note that the server sets default instructions which will be used if this
            field is not set and are visible in the `session.created` event at the
            start of the session.

        voice : typing.Optional[RealtimeSessionCreateRequestVoice]
            The voice the model uses to respond. Voice cannot be changed during the
            session once the model has responded with audio at least once. Current
            voice options are `alloy`, `ash`, `ballad`, `coral`, `echo` `sage`,
            `shimmer` and `verse`.

        input_audio_format : typing.Optional[RealtimeSessionCreateRequestInputAudioFormat]
            The format of input audio. Options are `pcm16`, `g711_ulaw`, or `g711_alaw`.
            For `pcm16`, input audio must be 16-bit PCM at a 24kHz sample rate,
            single channel (mono), and little-endian byte order.

        output_audio_format : typing.Optional[RealtimeSessionCreateRequestOutputAudioFormat]
            The format of output audio. Options are `pcm16`, `g711_ulaw`, or `g711_alaw`.
            For `pcm16`, output audio is sampled at a rate of 24kHz.

        input_audio_transcription : typing.Optional[RealtimeSessionCreateRequestInputAudioTranscription]
            Configuration for input audio transcription, defaults to off and can be  set to `null` to turn off once on. Input audio transcription is not native to the model, since the model consumes audio directly. Transcription runs  asynchronously through [OpenAI Whisper transcription](https://platform.openai.com/docs/api-reference/audio/createTranscription) and should be treated as rough guidance rather than the representation understood by the model. The client can optionally set the language and prompt for transcription, these fields will be passed to the Whisper API.

        turn_detection : typing.Optional[RealtimeSessionCreateRequestTurnDetection]
            Configuration for turn detection. Can be set to `null` to turn off. Server
            VAD means that the model will detect the start and end of speech based on
            audio volume and respond at the end of user speech.

        tools : typing.Optional[typing.Sequence[RealtimeSessionCreateRequestToolsItem]]
            Tools (functions) available to the model.

        tool_choice : typing.Optional[str]
            How the model chooses tools. Options are `auto`, `none`, `required`, or
            specify a function.

        temperature : typing.Optional[float]
            Sampling temperature for the model, limited to [0.6, 1.2]. Defaults to 0.8.

        max_response_output_tokens : typing.Optional[RealtimeSessionCreateRequestMaxResponseOutputTokens]
            Maximum number of output tokens for a single assistant response,
            inclusive of tool calls. Provide an integer between 1 and 4096 to
            limit output tokens, or `inf` for the maximum available tokens for a
            given model. Defaults to `inf`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RealtimeSessionCreateResponse
            Session created successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.realtime.create_realtime_session()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_realtime_session(
            modalities=modalities,
            model=model,
            instructions=instructions,
            voice=voice,
            input_audio_format=input_audio_format,
            output_audio_format=output_audio_format,
            input_audio_transcription=input_audio_transcription,
            turn_detection=turn_detection,
            tools=tools,
            tool_choice=tool_choice,
            temperature=temperature,
            max_response_output_tokens=max_response_output_tokens,
            request_options=request_options,
        )
        return _response.data
