

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .notification_category import NotificationCategory
from .notification_type import NotificationType


class NotificationResponse(UniversalBaseModel):
    """
    Schema for notification responses.
    """

    title: str = pydantic.Field()
    """
    Notification title
    """

    message: str = pydantic.Field()
    """
    Notification message
    """

    type: NotificationType = pydantic.Field()
    """
    Notification type
    """

    category: typing.Optional[NotificationCategory] = pydantic.Field(default=None)
    """
    Notification category
    """

    icon: typing.Optional[str] = pydantic.Field(default=None)
    """
    Lucide icon name
    """

    color: typing.Optional[str] = pydantic.Field(default=None)
    """
    Display color (hex or CSS name)
    """

    action_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    Action URL
    """

    action_label: typing.Optional[str] = pydantic.Field(default=None)
    """
    Action button label
    """

    metadata: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Additional notification data
    """

    id: int = pydantic.Field()
    """
    Notification ID
    """

    user_id: str = pydantic.Field()
    """
    User ID
    """

    is_read: bool = pydantic.Field()
    """
    Read status
    """

    read_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Read timestamp
    """

    created_at: dt.datetime = pydantic.Field()
    """
    Creation timestamp
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
