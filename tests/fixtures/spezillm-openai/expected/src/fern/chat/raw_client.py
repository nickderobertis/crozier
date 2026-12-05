

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..types.chat_completion_modalities import ChatCompletionModalities
from ..types.chat_completion_request_message import ChatCompletionRequestMessage
from ..types.chat_completion_stream_options import ChatCompletionStreamOptions
from ..types.chat_completion_tool import ChatCompletionTool
from ..types.chat_completion_tool_choice_option import ChatCompletionToolChoiceOption
from ..types.create_chat_completion_response import CreateChatCompletionResponse
from ..types.metadata import Metadata
from ..types.parallel_tool_calls import ParallelToolCalls
from ..types.prediction_content import PredictionContent
from ..types.reasoning_effort import ReasoningEffort
from .types.create_chat_completion_request_audio import CreateChatCompletionRequestAudio
from .types.create_chat_completion_request_model import CreateChatCompletionRequestModel
from .types.create_chat_completion_request_response_format import CreateChatCompletionRequestResponseFormat
from .types.create_chat_completion_request_service_tier import CreateChatCompletionRequestServiceTier
from .types.create_chat_completion_request_stop import CreateChatCompletionRequestStop
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawChatClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def create_chat_completion(
        self,
        *,
        messages: typing.Sequence[ChatCompletionRequestMessage],
        model: CreateChatCompletionRequestModel,
        store: typing.Optional[bool] = OMIT,
        reasoning_effort: typing.Optional[ReasoningEffort] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        frequency_penalty: typing.Optional[float] = OMIT,
        logit_bias: typing.Optional[typing.Dict[str, typing.Optional[int]]] = OMIT,
        logprobs: typing.Optional[bool] = OMIT,
        top_logprobs: typing.Optional[int] = OMIT,
        max_completion_tokens: typing.Optional[int] = OMIT,
        n: typing.Optional[int] = OMIT,
        modalities: typing.Optional[ChatCompletionModalities] = OMIT,
        prediction: typing.Optional[PredictionContent] = OMIT,
        audio: typing.Optional[CreateChatCompletionRequestAudio] = OMIT,
        presence_penalty: typing.Optional[float] = OMIT,
        response_format: typing.Optional[CreateChatCompletionRequestResponseFormat] = OMIT,
        seed: typing.Optional[int] = OMIT,
        service_tier: typing.Optional[CreateChatCompletionRequestServiceTier] = OMIT,
        stop: typing.Optional[CreateChatCompletionRequestStop] = OMIT,
        stream: typing.Optional[bool] = OMIT,
        stream_options: typing.Optional[ChatCompletionStreamOptions] = OMIT,
        temperature: typing.Optional[float] = OMIT,
        top_p: typing.Optional[float] = OMIT,
        tools: typing.Optional[typing.Sequence[ChatCompletionTool]] = OMIT,
        tool_choice: typing.Optional[ChatCompletionToolChoiceOption] = OMIT,
        parallel_tool_calls: typing.Optional[ParallelToolCalls] = OMIT,
        user: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateChatCompletionResponse]:
        """
        Parameters
        ----------
        messages : typing.Sequence[ChatCompletionRequestMessage]
            A list of messages comprising the conversation so far. Depending on the
            [model](/docs/models) you use, different message types (modalities) are
            supported, like [text](/docs/guides/text-generation),
            [images](/docs/guides/vision), and [audio](/docs/guides/audio).

        model : CreateChatCompletionRequestModel
            ID of the model to use. See the [model endpoint compatibility](/docs/models#model-endpoint-compatibility) table for details on which models work with the Chat API.

        store : typing.Optional[bool]
            Whether or not to store the output of this chat completion request for
            use in our [model distillation](/docs/guides/distillation) or
            [evals](/docs/guides/evals) products.

        reasoning_effort : typing.Optional[ReasoningEffort]

        metadata : typing.Optional[Metadata]

        frequency_penalty : typing.Optional[float]
            Number between -2.0 and 2.0. Positive values penalize new tokens based on
            their existing frequency in the text so far, decreasing the model's
            likelihood to repeat the same line verbatim.

        logit_bias : typing.Optional[typing.Dict[str, typing.Optional[int]]]
            Modify the likelihood of specified tokens appearing in the completion.

            Accepts a JSON object that maps tokens (specified by their token ID in the
            tokenizer) to an associated bias value from -100 to 100. Mathematically,
            the bias is added to the logits generated by the model prior to sampling.
            The exact effect will vary per model, but values between -1 and 1 should
            decrease or increase likelihood of selection; values like -100 or 100
            should result in a ban or exclusive selection of the relevant token.

        logprobs : typing.Optional[bool]
            Whether to return log probabilities of the output tokens or not. If true,
            returns the log probabilities of each output token returned in the
            `content` of `message`.

        top_logprobs : typing.Optional[int]
            An integer between 0 and 20 specifying the number of most likely tokens to
            return at each token position, each with an associated log probability.
            `logprobs` must be set to `true` if this parameter is used.

        max_completion_tokens : typing.Optional[int]
            An upper bound for the number of tokens that can be generated for a completion, including visible output tokens and [reasoning tokens](/docs/guides/reasoning).

        n : typing.Optional[int]
            How many chat completion choices to generate for each input message. Note that you will be charged based on the number of generated tokens across all of the choices. Keep `n` as `1` to minimize costs.

        modalities : typing.Optional[ChatCompletionModalities]

        prediction : typing.Optional[PredictionContent]
            Configuration for a [Predicted Output](/docs/guides/predicted-outputs),
            which can greatly improve response times when large parts of the model
            response are known ahead of time. This is most common when you are
            regenerating a file with only minor changes to most of the content.

        audio : typing.Optional[CreateChatCompletionRequestAudio]
            Parameters for audio output. Required when audio output is requested with
            `modalities: ["audio"]`. [Learn more](/docs/guides/audio).

        presence_penalty : typing.Optional[float]
            Number between -2.0 and 2.0. Positive values penalize new tokens based on
            whether they appear in the text so far, increasing the model's likelihood
            to talk about new topics.

        response_format : typing.Optional[CreateChatCompletionRequestResponseFormat]
            An object specifying the format that the model must output.

            Setting to `{ "type": "json_schema", "json_schema": {...} }` enables
            Structured Outputs which ensures the model will match your supplied JSON
            schema. Learn more in the [Structured Outputs
            guide](/docs/guides/structured-outputs).

            Setting to `{ "type": "json_object" }` enables JSON mode, which ensures
            the message the model generates is valid JSON.

            **Important:** when using JSON mode, you **must** also instruct the model
            to produce JSON yourself via a system or user message. Without this, the
            model may generate an unending stream of whitespace until the generation
            reaches the token limit, resulting in a long-running and seemingly "stuck"
            request. Also note that the message content may be partially cut off if
            `finish_reason="length"`, which indicates the generation exceeded
            `max_tokens` or the conversation exceeded the max context length.

        seed : typing.Optional[int]
            This feature is in Beta.
            If specified, our system will make a best effort to sample deterministically, such that repeated requests with the same `seed` and parameters should return the same result.
            Determinism is not guaranteed, and you should refer to the `system_fingerprint` response parameter to monitor changes in the backend.

        service_tier : typing.Optional[CreateChatCompletionRequestServiceTier]
            Specifies the latency tier to use for processing the request. This parameter is relevant for customers subscribed to the scale tier service:
              - If set to 'auto', and the Project is Scale tier enabled, the system will utilize scale tier credits until they are exhausted.
              - If set to 'auto', and the Project is not Scale tier enabled, the request will be processed using the default service tier with a lower uptime SLA and no latency guarantee.
              - If set to 'default', the request will be processed using the default service tier with a lower uptime SLA and no latency guarantee.
              - When not set, the default behavior is 'auto'.

        stop : typing.Optional[CreateChatCompletionRequestStop]
            Up to 4 sequences where the API will stop generating further tokens.

        stream : typing.Optional[bool]
            If set, partial message deltas will be sent, like in ChatGPT. Tokens will be sent as data-only [server-sent events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events#Event_stream_format) as they become available, with the stream terminated by a `data: [DONE]` message. [Example Python code](https://cookbook.openai.com/examples/how_to_stream_completions).

        stream_options : typing.Optional[ChatCompletionStreamOptions]

        temperature : typing.Optional[float]
            What sampling temperature to use, between 0 and 2. Higher values like 0.8 will make the output more random, while lower values like 0.2 will make it more focused and deterministic.
            We generally recommend altering this or `top_p` but not both.

        top_p : typing.Optional[float]
            An alternative to sampling with temperature, called nucleus sampling,
            where the model considers the results of the tokens with top_p probability
            mass. So 0.1 means only the tokens comprising the top 10% probability mass
            are considered.

            We generally recommend altering this or `temperature` but not both.

        tools : typing.Optional[typing.Sequence[ChatCompletionTool]]
            A list of tools the model may call. Currently, only functions are supported as a tool. Use this to provide a list of functions the model may generate JSON inputs for. A max of 128 functions are supported.

        tool_choice : typing.Optional[ChatCompletionToolChoiceOption]

        parallel_tool_calls : typing.Optional[ParallelToolCalls]

        user : typing.Optional[str]
            A unique identifier representing your end-user, which can help OpenAI to monitor and detect abuse. [Learn more](/docs/guides/safety-best-practices#end-user-ids).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CreateChatCompletionResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "chat/completions",
            method="POST",
            json={
                "messages": convert_and_respect_annotation_metadata(
                    object_=messages, annotation=typing.Sequence[ChatCompletionRequestMessage], direction="write"
                ),
                "model": convert_and_respect_annotation_metadata(
                    object_=model, annotation=CreateChatCompletionRequestModel, direction="write"
                ),
                "store": store,
                "reasoning_effort": reasoning_effort,
                "metadata": metadata,
                "frequency_penalty": frequency_penalty,
                "logit_bias": logit_bias,
                "logprobs": logprobs,
                "top_logprobs": top_logprobs,
                "max_completion_tokens": max_completion_tokens,
                "n": n,
                "modalities": modalities,
                "prediction": convert_and_respect_annotation_metadata(
                    object_=prediction, annotation=typing.Optional[PredictionContent], direction="write"
                ),
                "audio": convert_and_respect_annotation_metadata(
                    object_=audio, annotation=typing.Optional[CreateChatCompletionRequestAudio], direction="write"
                ),
                "presence_penalty": presence_penalty,
                "response_format": convert_and_respect_annotation_metadata(
                    object_=response_format, annotation=CreateChatCompletionRequestResponseFormat, direction="write"
                ),
                "seed": seed,
                "service_tier": service_tier,
                "stop": convert_and_respect_annotation_metadata(
                    object_=stop, annotation=CreateChatCompletionRequestStop, direction="write"
                ),
                "stream": stream,
                "stream_options": convert_and_respect_annotation_metadata(
                    object_=stream_options, annotation=typing.Optional[ChatCompletionStreamOptions], direction="write"
                ),
                "temperature": temperature,
                "top_p": top_p,
                "tools": convert_and_respect_annotation_metadata(
                    object_=tools, annotation=typing.Sequence[ChatCompletionTool], direction="write"
                ),
                "tool_choice": convert_and_respect_annotation_metadata(
                    object_=tool_choice, annotation=ChatCompletionToolChoiceOption, direction="write"
                ),
                "parallel_tool_calls": parallel_tool_calls,
                "user": user,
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
                    CreateChatCompletionResponse,
                    parse_obj_as(
                        type_=CreateChatCompletionResponse,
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


class AsyncRawChatClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def create_chat_completion(
        self,
        *,
        messages: typing.Sequence[ChatCompletionRequestMessage],
        model: CreateChatCompletionRequestModel,
        store: typing.Optional[bool] = OMIT,
        reasoning_effort: typing.Optional[ReasoningEffort] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        frequency_penalty: typing.Optional[float] = OMIT,
        logit_bias: typing.Optional[typing.Dict[str, typing.Optional[int]]] = OMIT,
        logprobs: typing.Optional[bool] = OMIT,
        top_logprobs: typing.Optional[int] = OMIT,
        max_completion_tokens: typing.Optional[int] = OMIT,
        n: typing.Optional[int] = OMIT,
        modalities: typing.Optional[ChatCompletionModalities] = OMIT,
        prediction: typing.Optional[PredictionContent] = OMIT,
        audio: typing.Optional[CreateChatCompletionRequestAudio] = OMIT,
        presence_penalty: typing.Optional[float] = OMIT,
        response_format: typing.Optional[CreateChatCompletionRequestResponseFormat] = OMIT,
        seed: typing.Optional[int] = OMIT,
        service_tier: typing.Optional[CreateChatCompletionRequestServiceTier] = OMIT,
        stop: typing.Optional[CreateChatCompletionRequestStop] = OMIT,
        stream: typing.Optional[bool] = OMIT,
        stream_options: typing.Optional[ChatCompletionStreamOptions] = OMIT,
        temperature: typing.Optional[float] = OMIT,
        top_p: typing.Optional[float] = OMIT,
        tools: typing.Optional[typing.Sequence[ChatCompletionTool]] = OMIT,
        tool_choice: typing.Optional[ChatCompletionToolChoiceOption] = OMIT,
        parallel_tool_calls: typing.Optional[ParallelToolCalls] = OMIT,
        user: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CreateChatCompletionResponse]:
        """
        Parameters
        ----------
        messages : typing.Sequence[ChatCompletionRequestMessage]
            A list of messages comprising the conversation so far. Depending on the
            [model](/docs/models) you use, different message types (modalities) are
            supported, like [text](/docs/guides/text-generation),
            [images](/docs/guides/vision), and [audio](/docs/guides/audio).

        model : CreateChatCompletionRequestModel
            ID of the model to use. See the [model endpoint compatibility](/docs/models#model-endpoint-compatibility) table for details on which models work with the Chat API.

        store : typing.Optional[bool]
            Whether or not to store the output of this chat completion request for
            use in our [model distillation](/docs/guides/distillation) or
            [evals](/docs/guides/evals) products.

        reasoning_effort : typing.Optional[ReasoningEffort]

        metadata : typing.Optional[Metadata]

        frequency_penalty : typing.Optional[float]
            Number between -2.0 and 2.0. Positive values penalize new tokens based on
            their existing frequency in the text so far, decreasing the model's
            likelihood to repeat the same line verbatim.

        logit_bias : typing.Optional[typing.Dict[str, typing.Optional[int]]]
            Modify the likelihood of specified tokens appearing in the completion.

            Accepts a JSON object that maps tokens (specified by their token ID in the
            tokenizer) to an associated bias value from -100 to 100. Mathematically,
            the bias is added to the logits generated by the model prior to sampling.
            The exact effect will vary per model, but values between -1 and 1 should
            decrease or increase likelihood of selection; values like -100 or 100
            should result in a ban or exclusive selection of the relevant token.

        logprobs : typing.Optional[bool]
            Whether to return log probabilities of the output tokens or not. If true,
            returns the log probabilities of each output token returned in the
            `content` of `message`.

        top_logprobs : typing.Optional[int]
            An integer between 0 and 20 specifying the number of most likely tokens to
            return at each token position, each with an associated log probability.
            `logprobs` must be set to `true` if this parameter is used.

        max_completion_tokens : typing.Optional[int]
            An upper bound for the number of tokens that can be generated for a completion, including visible output tokens and [reasoning tokens](/docs/guides/reasoning).

        n : typing.Optional[int]
            How many chat completion choices to generate for each input message. Note that you will be charged based on the number of generated tokens across all of the choices. Keep `n` as `1` to minimize costs.

        modalities : typing.Optional[ChatCompletionModalities]

        prediction : typing.Optional[PredictionContent]
            Configuration for a [Predicted Output](/docs/guides/predicted-outputs),
            which can greatly improve response times when large parts of the model
            response are known ahead of time. This is most common when you are
            regenerating a file with only minor changes to most of the content.

        audio : typing.Optional[CreateChatCompletionRequestAudio]
            Parameters for audio output. Required when audio output is requested with
            `modalities: ["audio"]`. [Learn more](/docs/guides/audio).

        presence_penalty : typing.Optional[float]
            Number between -2.0 and 2.0. Positive values penalize new tokens based on
            whether they appear in the text so far, increasing the model's likelihood
            to talk about new topics.

        response_format : typing.Optional[CreateChatCompletionRequestResponseFormat]
            An object specifying the format that the model must output.

            Setting to `{ "type": "json_schema", "json_schema": {...} }` enables
            Structured Outputs which ensures the model will match your supplied JSON
            schema. Learn more in the [Structured Outputs
            guide](/docs/guides/structured-outputs).

            Setting to `{ "type": "json_object" }` enables JSON mode, which ensures
            the message the model generates is valid JSON.

            **Important:** when using JSON mode, you **must** also instruct the model
            to produce JSON yourself via a system or user message. Without this, the
            model may generate an unending stream of whitespace until the generation
            reaches the token limit, resulting in a long-running and seemingly "stuck"
            request. Also note that the message content may be partially cut off if
            `finish_reason="length"`, which indicates the generation exceeded
            `max_tokens` or the conversation exceeded the max context length.

        seed : typing.Optional[int]
            This feature is in Beta.
            If specified, our system will make a best effort to sample deterministically, such that repeated requests with the same `seed` and parameters should return the same result.
            Determinism is not guaranteed, and you should refer to the `system_fingerprint` response parameter to monitor changes in the backend.

        service_tier : typing.Optional[CreateChatCompletionRequestServiceTier]
            Specifies the latency tier to use for processing the request. This parameter is relevant for customers subscribed to the scale tier service:
              - If set to 'auto', and the Project is Scale tier enabled, the system will utilize scale tier credits until they are exhausted.
              - If set to 'auto', and the Project is not Scale tier enabled, the request will be processed using the default service tier with a lower uptime SLA and no latency guarantee.
              - If set to 'default', the request will be processed using the default service tier with a lower uptime SLA and no latency guarantee.
              - When not set, the default behavior is 'auto'.

        stop : typing.Optional[CreateChatCompletionRequestStop]
            Up to 4 sequences where the API will stop generating further tokens.

        stream : typing.Optional[bool]
            If set, partial message deltas will be sent, like in ChatGPT. Tokens will be sent as data-only [server-sent events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events#Event_stream_format) as they become available, with the stream terminated by a `data: [DONE]` message. [Example Python code](https://cookbook.openai.com/examples/how_to_stream_completions).

        stream_options : typing.Optional[ChatCompletionStreamOptions]

        temperature : typing.Optional[float]
            What sampling temperature to use, between 0 and 2. Higher values like 0.8 will make the output more random, while lower values like 0.2 will make it more focused and deterministic.
            We generally recommend altering this or `top_p` but not both.

        top_p : typing.Optional[float]
            An alternative to sampling with temperature, called nucleus sampling,
            where the model considers the results of the tokens with top_p probability
            mass. So 0.1 means only the tokens comprising the top 10% probability mass
            are considered.

            We generally recommend altering this or `temperature` but not both.

        tools : typing.Optional[typing.Sequence[ChatCompletionTool]]
            A list of tools the model may call. Currently, only functions are supported as a tool. Use this to provide a list of functions the model may generate JSON inputs for. A max of 128 functions are supported.

        tool_choice : typing.Optional[ChatCompletionToolChoiceOption]

        parallel_tool_calls : typing.Optional[ParallelToolCalls]

        user : typing.Optional[str]
            A unique identifier representing your end-user, which can help OpenAI to monitor and detect abuse. [Learn more](/docs/guides/safety-best-practices#end-user-ids).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CreateChatCompletionResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "chat/completions",
            method="POST",
            json={
                "messages": convert_and_respect_annotation_metadata(
                    object_=messages, annotation=typing.Sequence[ChatCompletionRequestMessage], direction="write"
                ),
                "model": convert_and_respect_annotation_metadata(
                    object_=model, annotation=CreateChatCompletionRequestModel, direction="write"
                ),
                "store": store,
                "reasoning_effort": reasoning_effort,
                "metadata": metadata,
                "frequency_penalty": frequency_penalty,
                "logit_bias": logit_bias,
                "logprobs": logprobs,
                "top_logprobs": top_logprobs,
                "max_completion_tokens": max_completion_tokens,
                "n": n,
                "modalities": modalities,
                "prediction": convert_and_respect_annotation_metadata(
                    object_=prediction, annotation=typing.Optional[PredictionContent], direction="write"
                ),
                "audio": convert_and_respect_annotation_metadata(
                    object_=audio, annotation=typing.Optional[CreateChatCompletionRequestAudio], direction="write"
                ),
                "presence_penalty": presence_penalty,
                "response_format": convert_and_respect_annotation_metadata(
                    object_=response_format, annotation=CreateChatCompletionRequestResponseFormat, direction="write"
                ),
                "seed": seed,
                "service_tier": service_tier,
                "stop": convert_and_respect_annotation_metadata(
                    object_=stop, annotation=CreateChatCompletionRequestStop, direction="write"
                ),
                "stream": stream,
                "stream_options": convert_and_respect_annotation_metadata(
                    object_=stream_options, annotation=typing.Optional[ChatCompletionStreamOptions], direction="write"
                ),
                "temperature": temperature,
                "top_p": top_p,
                "tools": convert_and_respect_annotation_metadata(
                    object_=tools, annotation=typing.Sequence[ChatCompletionTool], direction="write"
                ),
                "tool_choice": convert_and_respect_annotation_metadata(
                    object_=tool_choice, annotation=ChatCompletionToolChoiceOption, direction="write"
                ),
                "parallel_tool_calls": parallel_tool_calls,
                "user": user,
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
                    CreateChatCompletionResponse,
                    parse_obj_as(
                        type_=CreateChatCompletionResponse,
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
