

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .abuseiam_user_notification_channel import AbuseiamUserNotificationChannel


class AbuseiamUserNotification(UniversalBaseModel):
    """
    A structure used to configure a notification to a user.
    """

    channel: typing.Optional[AbuseiamUserNotificationChannel] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
