

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .google_protobuf_timestamp import GoogleProtobufTimestamp
from .notification_v1notification_state import NotificationV1NotificationState


class NotificationV1Notification(UniversalBaseModel):
    id: typing.Optional[str] = None
    user_id: str
    title: str
    message: str
    state: typing.Optional[NotificationV1NotificationState] = None
    created_at: typing.Optional[GoogleProtobufTimestamp] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
