

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .usage_time_bucket_object import UsageTimeBucketObject
from .usage_time_bucket_result_item import UsageTimeBucketResultItem


class UsageTimeBucket(UniversalBaseModel):
    object: UsageTimeBucketObject
    start_time: int
    end_time: int
    result: typing.List[UsageTimeBucketResultItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
