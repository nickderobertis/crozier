

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .embedding_usage import EmbeddingUsage
from .model_public import ModelPublic


class EmbeddingPreview(UniversalBaseModel):
    copyable_sample_rows: int
    estimate_is_sampled: bool
    estimated_input_tokens: int
    estimated_microcredits: str
    estimated_storage_bytes: int
    missing_sample_rows: int
    model: ModelPublic
    sample_chunks: typing.List[str]
    sampled_rows: int
    source_rows: int
    usage: EmbeddingUsage

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
