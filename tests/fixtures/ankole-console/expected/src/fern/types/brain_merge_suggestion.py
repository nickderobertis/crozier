

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .brain_merge_page_summary import BrainMergePageSummary


class BrainMergeSuggestion(UniversalBaseModel):
    a: BrainMergePageSummary
    b: BrainMergePageSummary
    created_at: str
    id: str
    reason: str
    status: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
