

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .gemini_embedding import GeminiEmbedding


class GeminiEmbeddingConfig(UniversalBaseModel):
    component: typing.Optional[GeminiEmbedding] = pydantic.Field(default=None)
    """
    Configuration for the Gemini embedding model.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
