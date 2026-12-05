

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .metadata import Metadata
from .realtime_conversation_item_with_reference import RealtimeConversationItemWithReference
from .realtime_response_create_params_conversation import RealtimeResponseCreateParamsConversation
from .realtime_response_create_params_max_response_output_tokens import (
    RealtimeResponseCreateParamsMaxResponseOutputTokens,
)
from .realtime_response_create_params_modalities_item import RealtimeResponseCreateParamsModalitiesItem
from .realtime_response_create_params_output_audio_format import RealtimeResponseCreateParamsOutputAudioFormat
from .realtime_response_create_params_tools_item import RealtimeResponseCreateParamsToolsItem
from .realtime_response_create_params_voice import RealtimeResponseCreateParamsVoice


class RealtimeResponseCreateParams(UniversalBaseModel):
    """
    Create a new Realtime response with these parameters
    """

    modalities: typing.Optional[typing.List[RealtimeResponseCreateParamsModalitiesItem]] = pydantic.Field(default=None)
    """
    The set of modalities the model can respond with. To disable audio,
    set this to ["text"].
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

    voice: typing.Optional[RealtimeResponseCreateParamsVoice] = pydantic.Field(default=None)
    """
    The voice the model uses to respond. Voice cannot be changed during the 
    session once the model has responded with audio at least once. Current 
    voice options are `alloy`, `ash`, `ballad`, `coral`, `echo` `sage`, 
    `shimmer` and `verse`.
    """

    output_audio_format: typing.Optional[RealtimeResponseCreateParamsOutputAudioFormat] = pydantic.Field(default=None)
    """
    The format of output audio. Options are `pcm16`, `g711_ulaw`, or `g711_alaw`.
    """

    tools: typing.Optional[typing.List[RealtimeResponseCreateParamsToolsItem]] = pydantic.Field(default=None)
    """
    Tools (functions) available to the model.
    """

    tool_choice: typing.Optional[str] = pydantic.Field(default=None)
    """
    How the model chooses tools. Options are `auto`, `none`, `required`, or 
    specify a function, like `{"type": "function", "function": {"name": "my_function"}}`.
    """

    temperature: typing.Optional[float] = pydantic.Field(default=None)
    """
    Sampling temperature for the model, limited to [0.6, 1.2]. Defaults to 0.8.
    """

    max_response_output_tokens: typing.Optional[RealtimeResponseCreateParamsMaxResponseOutputTokens] = pydantic.Field(
        default=None
    )
    """
    Maximum number of output tokens for a single assistant response,
    inclusive of tool calls. Provide an integer between 1 and 4096 to
    limit output tokens, or `inf` for the maximum available tokens for a
    given model. Defaults to `inf`.
    """

    conversation: typing.Optional[RealtimeResponseCreateParamsConversation] = pydantic.Field(default=None)
    """
    Controls which conversation the response is added to. Currently supports
    `auto` and `none`, with `auto` as the default value. The `auto` value
    means that the contents of the response will be added to the default
    conversation. Set this to `none` to create an out-of-band response which 
    will not add items to default conversation.
    """

    metadata: typing.Optional[Metadata] = None
    input: typing.Optional[typing.List[RealtimeConversationItemWithReference]] = pydantic.Field(default=None)
    """
    Input items to include in the prompt for the model. Using this field
    creates a new context for this Response instead of using the default
    conversation. An empty array `[]` will clear the context for this Response.
    Note that this can include references to items from the default conversation.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
