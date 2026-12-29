

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .brain_model_status import BrainModelStatus


class BrainHealthModels(UniversalBaseModel):
    dreaming: BrainModelStatus
    embedding: BrainModelStatus
    extraction: BrainModelStatus
    rerank: BrainModelStatus
    web_fetch: BrainModelStatus

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
