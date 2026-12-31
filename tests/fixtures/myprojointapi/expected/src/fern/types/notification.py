

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .notification_type import NotificationType


class Notification(UniversalBaseModel):
    id: typing.Optional[int] = None
    user_id: typing.Optional[int] = None
    type: typing.Optional[NotificationType] = None
    read: typing.Optional[bool] = None
    data: typing.Optional[typing.Dict[str, typing.Any]] = None
    content: typing.Optional[str] = None
    created_at: typing.Optional[dt.datetime] = None
    updated_at: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
