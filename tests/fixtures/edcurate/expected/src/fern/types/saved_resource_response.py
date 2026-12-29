

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .judgment_result import JudgmentResult
from .resource_card import ResourceCard


class SavedResourceResponse(UniversalBaseModel):
    id: str
    preset_id: str
    search_query: str
    resource_url: str
    resource_data: ResourceCard
    evaluation_data: typing.Optional[JudgmentResult] = None
    evaluation_id: typing.Optional[str] = None
    saved_at: dt.datetime

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
