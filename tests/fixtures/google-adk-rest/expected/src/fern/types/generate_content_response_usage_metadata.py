

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .modality_token_count import ModalityTokenCount
from .traffic_type import TrafficType


class GenerateContentResponseUsageMetadata(UniversalBaseModel):
    """
    Usage metadata about the content generation request and response.

    This message provides a detailed breakdown of token usage and other relevant
    metrics. This data type is not supported in Gemini API.
    """

    cache_tokens_details: typing_extensions.Annotated[
        typing.Optional[typing.List[ModalityTokenCount]],
        FieldMetadata(alias="cacheTokensDetails"),
        pydantic.Field(
            alias="cacheTokensDetails",
            description="Output only. A detailed breakdown of the token count for each modality in the cached content.",
        ),
    ] = None
    """
    Output only. A detailed breakdown of the token count for each modality in the cached content.
    """

    cached_content_token_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="cachedContentTokenCount"),
        pydantic.Field(
            alias="cachedContentTokenCount",
            description="Output only. The number of tokens in the cached content that was used for this request.",
        ),
    ] = None
    """
    Output only. The number of tokens in the cached content that was used for this request.
    """

    candidates_token_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="candidatesTokenCount"),
        pydantic.Field(
            alias="candidatesTokenCount", description="The total number of tokens in the generated candidates."
        ),
    ] = None
    """
    The total number of tokens in the generated candidates.
    """

    candidates_tokens_details: typing_extensions.Annotated[
        typing.Optional[typing.List[ModalityTokenCount]],
        FieldMetadata(alias="candidatesTokensDetails"),
        pydantic.Field(
            alias="candidatesTokensDetails",
            description="Output only. A detailed breakdown of the token count for each modality in the generated candidates.",
        ),
    ] = None
    """
    Output only. A detailed breakdown of the token count for each modality in the generated candidates.
    """

    prompt_token_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="promptTokenCount"),
        pydantic.Field(
            alias="promptTokenCount",
            description="The total number of tokens in the prompt. This includes any text, images, or other media provided in the request. When `cached_content` is set, this also includes the number of tokens in the cached content.",
        ),
    ] = None
    """
    The total number of tokens in the prompt. This includes any text, images, or other media provided in the request. When `cached_content` is set, this also includes the number of tokens in the cached content.
    """

    prompt_tokens_details: typing_extensions.Annotated[
        typing.Optional[typing.List[ModalityTokenCount]],
        FieldMetadata(alias="promptTokensDetails"),
        pydantic.Field(
            alias="promptTokensDetails",
            description="Output only. A detailed breakdown of the token count for each modality in the prompt.",
        ),
    ] = None
    """
    Output only. A detailed breakdown of the token count for each modality in the prompt.
    """

    thoughts_token_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="thoughtsTokenCount"),
        pydantic.Field(
            alias="thoughtsTokenCount",
            description='Output only. The number of tokens that were part of the model\'s generated "thoughts" output, if applicable.',
        ),
    ] = None
    """
    Output only. The number of tokens that were part of the model's generated "thoughts" output, if applicable.
    """

    tool_use_prompt_token_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="toolUsePromptTokenCount"),
        pydantic.Field(
            alias="toolUsePromptTokenCount",
            description="Output only. The number of tokens in the results from tool executions, which are provided back to the model as input, if applicable.",
        ),
    ] = None
    """
    Output only. The number of tokens in the results from tool executions, which are provided back to the model as input, if applicable.
    """

    tool_use_prompt_tokens_details: typing_extensions.Annotated[
        typing.Optional[typing.List[ModalityTokenCount]],
        FieldMetadata(alias="toolUsePromptTokensDetails"),
        pydantic.Field(
            alias="toolUsePromptTokensDetails",
            description="Output only. A detailed breakdown by modality of the token counts from the results of tool executions, which are provided back to the model as input.",
        ),
    ] = None
    """
    Output only. A detailed breakdown by modality of the token counts from the results of tool executions, which are provided back to the model as input.
    """

    total_token_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="totalTokenCount"),
        pydantic.Field(
            alias="totalTokenCount",
            description="The total number of tokens for the entire request. This is the sum of `prompt_token_count`, `candidates_token_count`, `tool_use_prompt_token_count`, and `thoughts_token_count`.",
        ),
    ] = None
    """
    The total number of tokens for the entire request. This is the sum of `prompt_token_count`, `candidates_token_count`, `tool_use_prompt_token_count`, and `thoughts_token_count`.
    """

    traffic_type: typing_extensions.Annotated[
        typing.Optional[TrafficType],
        FieldMetadata(alias="trafficType"),
        pydantic.Field(alias="trafficType", description="Output only. The traffic type for this request."),
    ] = None
    """
    Output only. The traffic type for this request.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
