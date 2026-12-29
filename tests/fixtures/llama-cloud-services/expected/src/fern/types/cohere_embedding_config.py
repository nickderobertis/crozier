

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .cohere_embedding import CohereEmbedding


class CohereEmbeddingConfig(UniversalBaseModel):
    component: typing.Optional[CohereEmbedding] = pydantic.Field(default=None)
    """
    Configuration for the Cohere embedding model.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
