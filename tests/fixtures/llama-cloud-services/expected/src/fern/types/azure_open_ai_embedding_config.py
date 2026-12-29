

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .azure_open_ai_embedding import AzureOpenAiEmbedding


class AzureOpenAiEmbeddingConfig(UniversalBaseModel):
    component: typing.Optional[AzureOpenAiEmbedding] = pydantic.Field(default=None)
    """
    Configuration for the Azure OpenAI embedding model.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
