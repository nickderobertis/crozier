

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .notification_priority import NotificationPriority
from .notification_type import NotificationType


class Notification(UniversalBaseModel):
    effective_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="effectiveTime"),
        pydantic.Field(alias="effectiveTime", description="The time that the notification is taking effect."),
    ] = None
    """
    The time that the notification is taking effect.
    """

    note: typing.Optional[str] = pydantic.Field(default=None)
    """
    The notification note. A short description about the specific notification.
    """

    priority: typing.Optional[NotificationPriority] = pydantic.Field(default=None)
    """
    The notification priorities.
    """

    type: typing.Optional[NotificationType] = pydantic.Field(default=None)
    """
    The notification types.
    """

    expected_downtime_minutes: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="expectedDowntimeMinutes"),
        pydantic.Field(
            alias="expectedDowntimeMinutes",
            description="The expected downtime in minutes or absent if no downtime is expected.",
        ),
    ] = None
    """
    The expected downtime in minutes or absent if no downtime is expected.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
