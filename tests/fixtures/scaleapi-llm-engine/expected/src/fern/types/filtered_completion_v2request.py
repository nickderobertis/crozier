

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .chat_completion_stream_options import ChatCompletionStreamOptions
from .filtered_completion_v2request_prompt import FilteredCompletionV2RequestPrompt
from .filtered_completion_v2request_response_format import FilteredCompletionV2RequestResponseFormat
from .stop_configuration import StopConfiguration


class FilteredCompletionV2Request(UniversalBaseModel):
    best_of: typing.Optional[int] = pydantic.Field(default=None)
    """
    Generates `best_of` completions server-side and returns the "best" (the one with the highest log probability per token). Results cannot be streamed.
    
    When used with `n`, `best_of` controls the number of candidate completions and `n` specifies how many to return – `best_of` must be greater than `n`.
    
    **Note:** Because this parameter generates many completions, it can quickly consume your token quota. Use carefully and ensure that you have reasonable settings for `max_tokens` and `stop`.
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
    Whether to include the stop strings in output text.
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

    add_special_tokens: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If true (the default), special tokens (e.g. BOS) will be added to the prompt.
    """

    response_format: typing.Optional[FilteredCompletionV2RequestResponseFormat] = pydantic.Field(default=None)
    """
    Similar to chat completion, this parameter specifies the format of output. Only {'type': 'json_object'} or {'type': 'text' } is supported.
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

    model: typing.Optional[str] = None
    prompt: typing.Optional[FilteredCompletionV2RequestPrompt] = pydantic.Field(default=None)
    """
    The prompt(s) to generate completions for, encoded as a string, array of strings, array of tokens, or array of token arrays.
    
    Note that <|endoftext|> is the document separator that the model sees during training, so if a prompt is not specified the model will generate as if from the beginning of a new document.
    """

    echo: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Echo back the prompt in addition to the completion
    """

    frequency_penalty: typing.Optional[float] = pydantic.Field(default=None)
    """
    Number between -2.0 and 2.0. Positive values penalize new tokens based on their existing frequency in the text so far, decreasing the model's likelihood to repeat the same line verbatim.
    
    [See more information about frequency and presence penalties.](/docs/guides/text-generation)
    """

    logit_bias: typing.Optional[typing.Dict[str, typing.Optional[int]]] = pydantic.Field(default=None)
    """
    Modify the likelihood of specified tokens appearing in the completion.
    
    Accepts a JSON object that maps tokens (specified by their token ID in the GPT tokenizer) to an associated bias value from -100 to 100. You can use this [tokenizer tool](/tokenizer?view=bpe) to convert text to token IDs. Mathematically, the bias is added to the logits generated by the model prior to sampling. The exact effect will vary per model, but values between -1 and 1 should decrease or increase likelihood of selection; values like -100 or 100 should result in a ban or exclusive selection of the relevant token.
    
    As an example, you can pass `{"50256": -100}` to prevent the <|endoftext|> token from being generated.
    """

    logprobs: typing.Optional[int] = pydantic.Field(default=None)
    """
    Include the log probabilities on the `logprobs` most likely output tokens, as well the chosen tokens. For example, if `logprobs` is 5, the API will return a list of the 5 most likely tokens. The API will always return the `logprob` of the sampled token, so there may be up to `logprobs+1` elements in the response.
    
    The maximum value for `logprobs` is 5.
    """

    max_tokens: typing.Optional[int] = pydantic.Field(default=None)
    """
    The maximum number of [tokens](/tokenizer) that can be generated in the completion.
    
    The token count of your prompt plus `max_tokens` cannot exceed the model's context length. [Example Python code](https://cookbook.openai.com/examples/how_to_count_tokens_with_tiktoken) for counting tokens.
    """

    n: typing.Optional[int] = pydantic.Field(default=None)
    """
    How many completions to generate for each prompt.
    
    **Note:** Because this parameter generates many completions, it can quickly consume your token quota. Use carefully and ensure that you have reasonable settings for `max_tokens` and `stop`.
    """

    presence_penalty: typing.Optional[float] = pydantic.Field(default=None)
    """
    Number between -2.0 and 2.0. Positive values penalize new tokens based on whether they appear in the text so far, increasing the model's likelihood to talk about new topics.
    
    [See more information about frequency and presence penalties.](/docs/guides/text-generation)
    """

    seed: typing.Optional[int] = pydantic.Field(default=None)
    """
    If specified, our system will make a best effort to sample deterministically, such that repeated requests with the same `seed` and parameters should return the same result.
    
    Determinism is not guaranteed, and you should refer to the `system_fingerprint` response parameter to monitor changes in the backend.
    """

    stop: typing.Optional[StopConfiguration] = None
    stream: typing.Optional[bool] = None
    stream_options: typing.Optional[ChatCompletionStreamOptions] = None
    suffix: typing.Optional[str] = pydantic.Field(default=None)
    """
    The suffix that comes after a completion of inserted text.
    
    This parameter is only supported for `gpt-3.5-turbo-instruct`.
    """

    temperature: typing.Optional[float] = pydantic.Field(default=None)
    """
    What sampling temperature to use, between 0 and 2. Higher values like 0.8 will make the output more random, while lower values like 0.2 will make it more focused and deterministic.
    
    We generally recommend altering this or `top_p` but not both.
    """

    top_p: typing.Optional[float] = pydantic.Field(default=None)
    """
    An alternative to sampling with temperature, called nucleus sampling, where the model considers the results of the tokens with top_p probability mass. So 0.1 means only the tokens comprising the top 10% probability mass are considered.
    
    We generally recommend altering this or `temperature` but not both.
    """

    user: typing.Optional[str] = pydantic.Field(default=None)
    """
    A unique identifier representing your end-user, which can help OpenAI to monitor and detect abuse. [Learn more](/docs/guides/safety-best-practices#end-user-ids).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
