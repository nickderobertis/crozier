

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CreateAssistantRequestToolResourcesFileSearchVectorStoresItemChunkingStrategyStaticStatic(UniversalBaseModel):
    max_chunk_size_tokens: int = pydantic.Field()
    """
    The maximum number of tokens in each chunk. The default value is `800`. The minimum value is `100` and the maximum value is `4096`.
    """

    chunk_overlap_tokens: int = pydantic.Field()
    """
    The number of tokens that overlap between chunks. The default value is `400`.
    
    Note that the overlap must not exceed half of `max_chunk_size_tokens`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
