

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .usage_response_object import UsageResponseObject
from .usage_time_bucket import UsageTimeBucket


class UsageResponse(UniversalBaseModel):
    object: UsageResponseObject
    data: typing.List[UsageTimeBucket]
    has_more: bool
    next_page: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
