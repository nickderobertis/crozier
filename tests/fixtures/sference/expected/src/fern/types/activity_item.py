

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .activity_item_status import ActivityItemStatus
from .activity_item_type import ActivityItemType


class ActivityItem(UniversalBaseModel):
    id: str
    created_at: dt.datetime
    completed_at: typing.Optional[dt.datetime] = None
    status: ActivityItemStatus
    model: str
    custom_id: typing.Optional[str] = None
    type: ActivityItemType
    batch_id: typing.Optional[str] = None
    stream_id: typing.Optional[str] = None
    prompt_tokens: typing.Optional[int] = None
    completion_tokens: typing.Optional[int] = None
    total_tokens: typing.Optional[int] = None
    cached_prompt_tokens: typing.Optional[int] = None
    cost_micros: typing.Optional[int] = None
    error: typing.Optional[typing.Dict[str, typing.Any]] = None
    api_key_id: typing.Optional[str] = None
    api_key_name: typing.Optional[str] = None
    api_key_prefix: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
