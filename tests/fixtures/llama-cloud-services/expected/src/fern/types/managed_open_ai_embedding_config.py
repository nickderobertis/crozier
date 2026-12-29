

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .managed_open_ai_embedding import ManagedOpenAiEmbedding


class ManagedOpenAiEmbeddingConfig(UniversalBaseModel):
    component: typing.Optional[ManagedOpenAiEmbedding] = pydantic.Field(default=None)
    """
    Configuration for the Managed OpenAI embedding model.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
