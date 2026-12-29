

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .open_ai_embedding import OpenAiEmbedding


class OpenAiEmbeddingConfig(UniversalBaseModel):
    component: typing.Optional[OpenAiEmbedding] = pydantic.Field(default=None)
    """
    Configuration for the OpenAI embedding model.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
