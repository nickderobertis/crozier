

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .audio2 import Audio2
from .chat_completion_functions import ChatCompletionFunctions
from .chat_completion_request_message import ChatCompletionRequestMessage
from .chat_completion_stream_options import ChatCompletionStreamOptions
from .chat_completion_tool import ChatCompletionTool
from .chat_completion_tool_choice_option import ChatCompletionToolChoiceOption
from .filtered_chat_completion_v2request_function_call import FilteredChatCompletionV2RequestFunctionCall
from .filtered_chat_completion_v2request_response_format import FilteredChatCompletionV2RequestResponseFormat
from .metadata import Metadata
from .parallel_tool_calls import ParallelToolCalls
from .prediction_content import PredictionContent
from .reasoning_effort import ReasoningEffort
from .response_modalities import ResponseModalities
from .service_tier import ServiceTier
from .stop_configuration import StopConfiguration
from .web_search_options import WebSearchOptions


class FilteredChatCompletionV2Request(UniversalBaseModel):
    best_of: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of output sequences that are generated from the prompt.
                From these `best_of` sequences, the top `n` sequences are returned.
                `best_of` must be greater than or equal to `n`. This is treated as
                the beam width when `use_beam_search` is True. By default, `best_of`
                is set to `n`.
    """

    top_k: typing.Optional[int] = pydantic.Field(default=None)
    """
    Controls the number of top tokens to consider. -1 means consider all tokens.
    """

    min_p: typing.Optional[float] = pydantic.Field(default=None)
    """
    Float that represents the minimum probability for a token to be
                considered, relative to the probability of the most likely token.
                Must be in [0, 1]. Set to 0 to disable this.
    """

    use_beam_search: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether to use beam search for sampling.
    """

    length_penalty: typing.Optional[float] = pydantic.Field(default=None)
    """
    Float that penalizes sequences based on their length.
                Used in beam search.
    """

    repetition_penalty: typing.Optional[float] = pydantic.Field(default=None)
    """
    Float that penalizes new tokens based on whether
                they appear in the prompt and the generated text so far. Values > 1
                encourage the model to use new tokens, while values < 1 encourage
                the model to repeat tokens.
    """

    early_stopping: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Controls the stopping condition for beam search. It
                accepts the following values: `True`, where the generation stops as
                soon as there are `best_of` complete candidates; `False`, where an
                heuristic is applied and the generation stops when is it very
                unlikely to find better candidates; `"never"`, where the beam search
                procedure only stops when there cannot be better candidates
                (canonical beam search algorithm).
    """

    stop_token_ids: typing.Optional[typing.List[int]] = pydantic.Field(default=None)
    """
    List of tokens that stop the generation when they are
                generated. The returned output will contain the stop tokens unless
                the stop tokens are special tokens.
    """

    include_stop_str_in_output: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether to include the stop strings in
                output text. Defaults to False.
    """

    ignore_eos: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether to ignore the EOS token and continue generating
                tokens after the EOS token is generated.
    """

    min_tokens: typing.Optional[int] = pydantic.Field(default=None)
    """
    Minimum number of tokens to generate per output sequence
                before EOS or stop_token_ids can be generated
    """

    skip_special_tokens: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether to skip special tokens in the output. Only supported in vllm.
    """

    spaces_between_special_tokens: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether to add spaces between special tokens in the output. Only supported in vllm.
    """

    echo: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If true, the new message will be prepended with the last message if they belong to the same role.
    """

    add_generation_prompt: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If true, the generation prompt will be added to the chat template. This is a parameter used by chat template in tokenizer config of the model.
    """

    continue_final_message: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If this is set, the chat will be formatted so that the final message in the chat is open-ended, without any EOS tokens. The model will continue this message rather than starting a new one. This allows you to "prefill" part of the model's response for it. Cannot be used at the same time as `add_generation_prompt`.
    """

    add_special_tokens: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If true, special tokens (e.g. BOS) will be added to the prompt on top of what is added by the chat template. For most models, the chat template takes care of adding the special tokens so this should be set to false (as is the default).
    """

    documents: typing.Optional[typing.List[typing.Dict[str, str]]] = pydantic.Field(default=None)
    """
    A list of dicts representing documents that will be accessible to the model if it is performing RAG (retrieval-augmented generation). If the template does not support RAG, this argument will have no effect. We recommend that each document should be a dict containing "title" and "text" keys.
    """

    chat_template: typing.Optional[str] = pydantic.Field(default=None)
    """
    A Jinja template to use for this conversion. As of transformers v4.44, default chat template is no longer allowed, so you must provide a chat template if the model's tokenizer does not define one and no override template is given
    """

    chat_template_kwargs: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Additional kwargs to pass to the template renderer. Will be accessible by the chat template.
    """

    guided_json: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    JSON schema for guided decoding. Only supported in vllm.
    """

    guided_regex: typing.Optional[str] = pydantic.Field(default=None)
    """
    Regex for guided decoding. Only supported in vllm.
    """

    guided_choice: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Choices for guided decoding. Only supported in vllm.
    """

    guided_grammar: typing.Optional[str] = pydantic.Field(default=None)
    """
    Context-free grammar for guided decoding. Only supported in vllm.
    """

    guided_decoding_backend: typing.Optional[str] = pydantic.Field(default=None)
    """
    If specified, will override the default guided decoding backend of the server for this specific request. If set, must be either 'outlines' / 'lm-format-enforcer'
    """

    guided_whitespace_pattern: typing.Optional[str] = pydantic.Field(default=None)
    """
    If specified, will override the default whitespace pattern for guided json decoding.
    """

    priority: typing.Optional[int] = pydantic.Field(default=None)
    """
    The priority of the request (lower means earlier handling; default: 0). Any priority other than 0 will raise an error if the served model does not use priority scheduling.
    """

    metadata: typing.Optional[Metadata] = None
    temperature: typing.Optional[float] = pydantic.Field(default=None)
    """
    What sampling temperature to use, between 0 and 2. Higher values like 0.8 will make the output more random, while lower values like 0.2 will make it more focused and deterministic.
    We generally recommend altering this or `top_p` but not both.
    """

    top_p: typing.Optional[float] = pydantic.Field(default=None)
    """
    An alternative to sampling with temperature, called nucleus sampling,
    where the model considers the results of the tokens with top_p probability
    mass. So 0.1 means only the tokens comprising the top 10% probability mass
    are considered.
    
    We generally recommend altering this or `temperature` but not both.
    """

    user: typing.Optional[str] = pydantic.Field(default=None)
    """
    A unique identifier representing your end-user, which can help OpenAI to monitor and detect abuse. [Learn more](/docs/guides/safety-best-practices#end-user-ids).
    """

    service_tier: typing.Optional[ServiceTier] = None
    messages: typing.List[ChatCompletionRequestMessage] = pydantic.Field()
    """
    A list of messages comprising the conversation so far. Depending on the
    [model](/docs/models) you use, different message types (modalities) are
    supported, like [text](/docs/guides/text-generation),
    [images](/docs/guides/vision), and [audio](/docs/guides/audio).
    """

    model: typing.Optional[str] = None
    modalities: typing.Optional[ResponseModalities] = None
    reasoning_effort: typing.Optional[ReasoningEffort] = None
    max_completion_tokens: typing.Optional[int] = pydantic.Field(default=None)
    """
    An upper bound for the number of tokens that can be generated for a completion, including visible output tokens and [reasoning tokens](/docs/guides/reasoning).
    """

    frequency_penalty: typing.Optional[float] = pydantic.Field(default=None)
    """
    Number between -2.0 and 2.0. Positive values penalize new tokens based on
    their existing frequency in the text so far, decreasing the model's
    likelihood to repeat the same line verbatim.
    """

    presence_penalty: typing.Optional[float] = pydantic.Field(default=None)
    """
    Number between -2.0 and 2.0. Positive values penalize new tokens based on
    whether they appear in the text so far, increasing the model's likelihood
    to talk about new topics.
    """

    web_search_options: typing.Optional[WebSearchOptions] = pydantic.Field(default=None)
    """
    This tool searches the web for relevant results to use in a response.
    Learn more about the [web search tool](/docs/guides/tools-web-search?api-mode=chat).
    """

    top_logprobs: typing.Optional[int] = pydantic.Field(default=None)
    """
    An integer between 0 and 20 specifying the number of most likely tokens to
    return at each token position, each with an associated log probability.
    `logprobs` must be set to `true` if this parameter is used.
    """

    response_format: typing.Optional[FilteredChatCompletionV2RequestResponseFormat] = pydantic.Field(default=None)
    """
    An object specifying the format that the model must output.
    
    Setting to `{ "type": "json_schema", "json_schema": {...} }` enables
    Structured Outputs which ensures the model will match your supplied JSON
    schema. Learn more in the [Structured Outputs
    guide](/docs/guides/structured-outputs).
    
    Setting to `{ "type": "json_object" }` enables the older JSON mode, which
    ensures the message the model generates is valid JSON. Using `json_schema`
    is preferred for models that support it.
    """

    audio: typing.Optional[Audio2] = pydantic.Field(default=None)
    """
    Parameters for audio output. Required when audio output is requested with
    `modalities: ["audio"]`. [Learn more](/docs/guides/audio).
    """

    store: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether or not to store the output of this chat completion request for 
    use in our [model distillation](/docs/guides/distillation) or
    [evals](/docs/guides/evals) products.
    """

    stream: typing.Optional[bool] = None
    stop: typing.Optional[StopConfiguration] = None
    logit_bias: typing.Optional[typing.Dict[str, typing.Optional[int]]] = pydantic.Field(default=None)
    """
    Modify the likelihood of specified tokens appearing in the completion.
    
    Accepts a JSON object that maps tokens (specified by their token ID in the
    tokenizer) to an associated bias value from -100 to 100. Mathematically,
    the bias is added to the logits generated by the model prior to sampling.
    The exact effect will vary per model, but values between -1 and 1 should
    decrease or increase likelihood of selection; values like -100 or 100
    should result in a ban or exclusive selection of the relevant token.
    """

    logprobs: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether to return log probabilities of the output tokens or not. If true,
    returns the log probabilities of each output token returned in the
    `content` of `message`.
    """

    max_tokens: typing.Optional[int] = pydantic.Field(default=None)
    """
    The maximum number of [tokens](/tokenizer) that can be generated in the
    chat completion. This value can be used to control
    [costs](https://openai.com/api/pricing/) for text generated via API.
    
    This value is now deprecated in favor of `max_completion_tokens`, and is
    not compatible with [o-series models](/docs/guides/reasoning).
    """

    n: typing.Optional[int] = pydantic.Field(default=None)
    """
    How many chat completion choices to generate for each input message. Note that you will be charged based on the number of generated tokens across all of the choices. Keep `n` as `1` to minimize costs.
    """

    prediction: typing.Optional[PredictionContent] = pydantic.Field(default=None)
    """
    Configuration for a [Predicted Output](/docs/guides/predicted-outputs),
    which can greatly improve response times when large parts of the model
    response are known ahead of time. This is most common when you are
    regenerating a file with only minor changes to most of the content.
    """

    seed: typing.Optional[int] = pydantic.Field(default=None)
    """
    This feature is in Beta.
    If specified, our system will make a best effort to sample deterministically, such that repeated requests with the same `seed` and parameters should return the same result.
    Determinism is not guaranteed, and you should refer to the `system_fingerprint` response parameter to monitor changes in the backend.
    """

    stream_options: typing.Optional[ChatCompletionStreamOptions] = None
    tools: typing.Optional[typing.List[ChatCompletionTool]] = pydantic.Field(default=None)
    """
    A list of tools the model may call. Currently, only functions are supported as a tool. Use this to provide a list of functions the model may generate JSON inputs for. A max of 128 functions are supported.
    """

    tool_choice: typing.Optional[ChatCompletionToolChoiceOption] = None
    parallel_tool_calls: typing.Optional[ParallelToolCalls] = None
    function_call: typing.Optional[FilteredChatCompletionV2RequestFunctionCall] = pydantic.Field(default=None)
    """
    Deprecated in favor of `tool_choice`.
    
    Controls which (if any) function is called by the model.
    
    `none` means the model will not call a function and instead generates a
    message.
    
    `auto` means the model can pick between generating a message or calling a
    function.
    
    Specifying a particular function via `{"name": "my_function"}` forces the
    model to call that function.
    
    `none` is the default when no functions are present. `auto` is the default
    if functions are present.
    """

    functions: typing.Optional[typing.List[ChatCompletionFunctions]] = pydantic.Field(default=None)
    """
    Deprecated in favor of `tools`.
    
    A list of functions the model may generate JSON inputs for.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
