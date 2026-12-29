

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.azure_open_ai_embedding import AzureOpenAiEmbedding
from ...types.bedrock_embedding import BedrockEmbedding
from ...types.cohere_embedding import CohereEmbedding
from ...types.gemini_embedding import GeminiEmbedding
from ...types.hugging_face_inference_api_embedding import HuggingFaceInferenceApiEmbedding
from ...types.open_ai_embedding import OpenAiEmbedding
from ...types.vertex_text_embedding import VertexTextEmbedding


class EmbeddingModelConfigCreateEmbeddingConfig_AzureEmbedding(UniversalBaseModel):
    """
    The embedding configuration for the embedding model config.
    """

    type: typing.Literal["AZURE_EMBEDDING"] = "AZURE_EMBEDDING"
    component: typing.Optional[AzureOpenAiEmbedding] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class EmbeddingModelConfigCreateEmbeddingConfig_BedrockEmbedding(UniversalBaseModel):
    """
    The embedding configuration for the embedding model config.
    """

    type: typing.Literal["BEDROCK_EMBEDDING"] = "BEDROCK_EMBEDDING"
    component: typing.Optional[BedrockEmbedding] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class EmbeddingModelConfigCreateEmbeddingConfig_CohereEmbedding(UniversalBaseModel):
    """
    The embedding configuration for the embedding model config.
    """

    type: typing.Literal["COHERE_EMBEDDING"] = "COHERE_EMBEDDING"
    component: typing.Optional[CohereEmbedding] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class EmbeddingModelConfigCreateEmbeddingConfig_GeminiEmbedding(UniversalBaseModel):
    """
    The embedding configuration for the embedding model config.
    """

    type: typing.Literal["GEMINI_EMBEDDING"] = "GEMINI_EMBEDDING"
    component: typing.Optional[GeminiEmbedding] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class EmbeddingModelConfigCreateEmbeddingConfig_HuggingfaceApiEmbedding(UniversalBaseModel):
    """
    The embedding configuration for the embedding model config.
    """

    type: typing.Literal["HUGGINGFACE_API_EMBEDDING"] = "HUGGINGFACE_API_EMBEDDING"
    component: typing.Optional[HuggingFaceInferenceApiEmbedding] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class EmbeddingModelConfigCreateEmbeddingConfig_OpenaiEmbedding(UniversalBaseModel):
    """
    The embedding configuration for the embedding model config.
    """

    type: typing.Literal["OPENAI_EMBEDDING"] = "OPENAI_EMBEDDING"
    component: typing.Optional[OpenAiEmbedding] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class EmbeddingModelConfigCreateEmbeddingConfig_VertexaiEmbedding(UniversalBaseModel):
    """
    The embedding configuration for the embedding model config.
    """

    type: typing.Literal["VERTEXAI_EMBEDDING"] = "VERTEXAI_EMBEDDING"
    component: typing.Optional[VertexTextEmbedding] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


EmbeddingModelConfigCreateEmbeddingConfig = typing_extensions.Annotated[
    typing.Union[
        EmbeddingModelConfigCreateEmbeddingConfig_AzureEmbedding,
        EmbeddingModelConfigCreateEmbeddingConfig_BedrockEmbedding,
        EmbeddingModelConfigCreateEmbeddingConfig_CohereEmbedding,
        EmbeddingModelConfigCreateEmbeddingConfig_GeminiEmbedding,
        EmbeddingModelConfigCreateEmbeddingConfig_HuggingfaceApiEmbedding,
        EmbeddingModelConfigCreateEmbeddingConfig_OpenaiEmbedding,
        EmbeddingModelConfigCreateEmbeddingConfig_VertexaiEmbedding,
    ],
    pydantic.Field(discriminator="type"),
]
