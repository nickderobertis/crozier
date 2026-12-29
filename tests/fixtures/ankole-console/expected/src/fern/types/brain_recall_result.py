

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .brain_recall_chunk import BrainRecallChunk
from .brain_recall_claim import BrainRecallClaim


class BrainRecallResult(UniversalBaseModel):
    chunks: typing.List[BrainRecallChunk]
    claims: typing.List[BrainRecallClaim]
    sanitized_count: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
