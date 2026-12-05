

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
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
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawRealtimeClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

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
    ) -> HttpResponse[RealtimeSessionCreateResponse]:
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
        HttpResponse[RealtimeSessionCreateResponse]
            Session created successfully.
        """
        _response = self._client_wrapper.httpx_client.request(
            "realtime/sessions",
            method="POST",
            json={
                "modalities": modalities,
                "model": model,
                "instructions": instructions,
                "voice": voice,
                "input_audio_format": input_audio_format,
                "output_audio_format": output_audio_format,
                "input_audio_transcription": convert_and_respect_annotation_metadata(
                    object_=input_audio_transcription,
                    annotation=RealtimeSessionCreateRequestInputAudioTranscription,
                    direction="write",
                ),
                "turn_detection": convert_and_respect_annotation_metadata(
                    object_=turn_detection, annotation=RealtimeSessionCreateRequestTurnDetection, direction="write"
                ),
                "tools": convert_and_respect_annotation_metadata(
                    object_=tools, annotation=typing.Sequence[RealtimeSessionCreateRequestToolsItem], direction="write"
                ),
                "tool_choice": tool_choice,
                "temperature": temperature,
                "max_response_output_tokens": convert_and_respect_annotation_metadata(
                    object_=max_response_output_tokens,
                    annotation=RealtimeSessionCreateRequestMaxResponseOutputTokens,
                    direction="write",
                ),
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RealtimeSessionCreateResponse,
                    parse_obj_as(
                        type_=RealtimeSessionCreateResponse,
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


class AsyncRawRealtimeClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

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
    ) -> AsyncHttpResponse[RealtimeSessionCreateResponse]:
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
        AsyncHttpResponse[RealtimeSessionCreateResponse]
            Session created successfully.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "realtime/sessions",
            method="POST",
            json={
                "modalities": modalities,
                "model": model,
                "instructions": instructions,
                "voice": voice,
                "input_audio_format": input_audio_format,
                "output_audio_format": output_audio_format,
                "input_audio_transcription": convert_and_respect_annotation_metadata(
                    object_=input_audio_transcription,
                    annotation=RealtimeSessionCreateRequestInputAudioTranscription,
                    direction="write",
                ),
                "turn_detection": convert_and_respect_annotation_metadata(
                    object_=turn_detection, annotation=RealtimeSessionCreateRequestTurnDetection, direction="write"
                ),
                "tools": convert_and_respect_annotation_metadata(
                    object_=tools, annotation=typing.Sequence[RealtimeSessionCreateRequestToolsItem], direction="write"
                ),
                "tool_choice": tool_choice,
                "temperature": temperature,
                "max_response_output_tokens": convert_and_respect_annotation_metadata(
                    object_=max_response_output_tokens,
                    annotation=RealtimeSessionCreateRequestMaxResponseOutputTokens,
                    direction="write",
                ),
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RealtimeSessionCreateResponse,
                    parse_obj_as(
                        type_=RealtimeSessionCreateResponse,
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
