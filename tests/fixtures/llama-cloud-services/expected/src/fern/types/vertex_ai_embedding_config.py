

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .vertex_text_embedding import VertexTextEmbedding


class VertexAiEmbeddingConfig(UniversalBaseModel):
    component: typing.Optional[VertexTextEmbedding] = pydantic.Field(default=None)
    """
    Configuration for the VertexAI embedding model.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
