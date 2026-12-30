

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .index_memory_estimate_row import IndexMemoryEstimateRow


class IndexMemoryEstimateResponse(UniversalBaseModel):
    request_id: str
    rows: typing.List[IndexMemoryEstimateRow]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
