

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SentenceChunkingConfig(UniversalBaseModel):
    chunk_size: typing.Optional[int] = None
    chunk_overlap: typing.Optional[int] = None
    separator: typing.Optional[str] = None
    paragraph_separator: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
