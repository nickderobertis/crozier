

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .bedrock_embedding import BedrockEmbedding


class BedrockEmbeddingConfig(UniversalBaseModel):
    component: typing.Optional[BedrockEmbedding] = pydantic.Field(default=None)
    """
    Configuration for the Bedrock embedding model.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
