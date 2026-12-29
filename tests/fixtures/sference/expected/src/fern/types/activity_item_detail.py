

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .activity_item_detail_status import ActivityItemDetailStatus
from .activity_item_detail_type import ActivityItemDetailType


class ActivityItemDetail(UniversalBaseModel):
    id: str
    status: ActivityItemDetailStatus
    model: str
    custom_id: typing.Optional[str] = None
    type: ActivityItemDetailType
    batch_id: typing.Optional[str] = None
    stream_id: typing.Optional[str] = None
    created_at: dt.datetime
    completed_at: typing.Optional[dt.datetime] = None
    prompt_tokens: typing.Optional[int] = None
    completion_tokens: typing.Optional[int] = None
    total_tokens: typing.Optional[int] = None
    cached_prompt_tokens: typing.Optional[int] = None
    cost_micros: typing.Optional[int] = None
    body_json: typing.Dict[str, typing.Any]
    result_json: typing.Optional[typing.Dict[str, typing.Any]] = None
    error_json: typing.Optional[typing.Dict[str, typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
