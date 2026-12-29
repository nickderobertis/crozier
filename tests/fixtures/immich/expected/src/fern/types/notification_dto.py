

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .notification_level import NotificationLevel
from .notification_type import NotificationType


class NotificationDto(UniversalBaseModel):
    created_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt", description="Creation date")
    ]
    """
    Creation date
    """

    data: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Additional notification data
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Notification description
    """

    id: str = pydantic.Field()
    """
    Notification ID
    """

    level: NotificationLevel
    read_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="readAt"),
        pydantic.Field(alias="readAt", description="Date when notification was read"),
    ] = None
    """
    Date when notification was read
    """

    title: str = pydantic.Field()
    """
    Notification title
    """

    type: NotificationType

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
