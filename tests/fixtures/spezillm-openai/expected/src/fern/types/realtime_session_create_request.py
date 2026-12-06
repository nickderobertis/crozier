

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .realtime_session_create_request_input_audio_format import RealtimeSessionCreateRequestInputAudioFormat
from .realtime_session_create_request_input_audio_transcription import (
    RealtimeSessionCreateRequestInputAudioTranscription,
)
from .realtime_session_create_request_max_response_output_tokens import (
    RealtimeSessionCreateRequestMaxResponseOutputTokens,
)
from .realtime_session_create_request_model import RealtimeSessionCreateRequestModel
from .realtime_session_create_request_output_audio_format import RealtimeSessionCreateRequestOutputAudioFormat
from .realtime_session_create_request_tools_item import RealtimeSessionCreateRequestToolsItem
from .realtime_session_create_request_turn_detection import RealtimeSessionCreateRequestTurnDetection
from .realtime_session_create_request_voice import RealtimeSessionCreateRequestVoice


class RealtimeSessionCreateRequest(UniversalBaseModel):
    """
    Realtime session object configuration.
    """

    modalities: typing.Optional[typing.Any] = pydantic.Field(default=None)
    """
    The set of modalities the model can respond with. To disable audio,
    set this to ["text"].
    """

    model: typing.Optional[RealtimeSessionCreateRequestModel] = pydantic.Field(default=None)
    """
    The Realtime model used for this session.
    """

    instructions: typing.Optional[str] = pydantic.Field(default=None)
    """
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
    """

    voice: typing.Optional[RealtimeSessionCreateRequestVoice] = pydantic.Field(default=None)
    """
    The voice the model uses to respond. Voice cannot be changed during the 
    session once the model has responded with audio at least once. Current 
    voice options are `alloy`, `ash`, `ballad`, `coral`, `echo` `sage`, 
    `shimmer` and `verse`.
    """

    input_audio_format: typing.Optional[RealtimeSessionCreateRequestInputAudioFormat] = pydantic.Field(default=None)
    """
    The format of input audio. Options are `pcm16`, `g711_ulaw`, or `g711_alaw`.
    For `pcm16`, input audio must be 16-bit PCM at a 24kHz sample rate, 
    single channel (mono), and little-endian byte order.
    """

    output_audio_format: typing.Optional[RealtimeSessionCreateRequestOutputAudioFormat] = pydantic.Field(default=None)
    """
    The format of output audio. Options are `pcm16`, `g711_ulaw`, or `g711_alaw`.
    For `pcm16`, output audio is sampled at a rate of 24kHz.
    """

    input_audio_transcription: typing.Optional[RealtimeSessionCreateRequestInputAudioTranscription] = pydantic.Field(
        default=None
    )
    """
    Configuration for input audio transcription, defaults to off and can be  set to `null` to turn off once on. Input audio transcription is not native to the model, since the model consumes audio directly. Transcription runs  asynchronously through [OpenAI Whisper transcription](https://platform.openai.com/docs/api-reference/audio/createTranscription) and should be treated as rough guidance rather than the representation understood by the model. The client can optionally set the language and prompt for transcription, these fields will be passed to the Whisper API.
    """

    turn_detection: typing.Optional[RealtimeSessionCreateRequestTurnDetection] = pydantic.Field(default=None)
    """
    Configuration for turn detection. Can be set to `null` to turn off. Server 
    VAD means that the model will detect the start and end of speech based on 
    audio volume and respond at the end of user speech.
    """

    tools: typing.Optional[typing.List[RealtimeSessionCreateRequestToolsItem]] = pydantic.Field(default=None)
    """
    Tools (functions) available to the model.
    """

    tool_choice: typing.Optional[str] = pydantic.Field(default=None)
    """
    How the model chooses tools. Options are `auto`, `none`, `required`, or 
    specify a function.
    """

    temperature: typing.Optional[float] = pydantic.Field(default=None)
    """
    Sampling temperature for the model, limited to [0.6, 1.2]. Defaults to 0.8.
    """

    max_response_output_tokens: typing.Optional[RealtimeSessionCreateRequestMaxResponseOutputTokens] = pydantic.Field(
        default=None
    )
    """
    Maximum number of output tokens for a single assistant response,
    inclusive of tool calls. Provide an integer between 1 and 4096 to
    limit output tokens, or `inf` for the maximum available tokens for a
    given model. Defaults to `inf`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
