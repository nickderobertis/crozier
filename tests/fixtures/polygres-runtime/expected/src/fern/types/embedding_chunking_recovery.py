

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .embedding_chunking_sample import EmbeddingChunkingSample


class EmbeddingChunkingRecovery(UniversalBaseModel):
    blocked_rows: int
    eligible_rows: int
    expected_version: int
    max_input_tokens: int
    retried_rows: typing.Optional[int] = None
    samples: typing.List[EmbeddingChunkingSample]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
