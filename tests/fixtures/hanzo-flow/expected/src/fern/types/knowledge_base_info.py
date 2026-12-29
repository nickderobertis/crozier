

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class KnowledgeBaseInfo(UniversalBaseModel):
    id: str
    name: str
    embedding_provider: typing.Optional[str] = None
    embedding_model: typing.Optional[str] = None
    size: typing.Optional[int] = None
    words: typing.Optional[int] = None
    characters: typing.Optional[int] = None
    chunks: typing.Optional[int] = None
    avg_chunk_size: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
