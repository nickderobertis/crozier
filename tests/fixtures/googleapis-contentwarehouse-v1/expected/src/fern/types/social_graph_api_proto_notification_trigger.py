

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_type_time_of_day import GoogleTypeTimeOfDay


class SocialGraphApiProtoNotificationTrigger(UniversalBaseModel):
    """
    Used in PeopleAPI layers + FBS/ContactsService (not in ProfileService)
    """

    days_before_active_date: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="daysBeforeActiveDate"),
        pydantic.Field(
            alias="daysBeforeActiveDate",
            description="Positive number of days before active date. The value 0 will denote a notification on the same day.",
        ),
    ] = None
    """
    Positive number of days before active date. The value 0 will denote a notification on the same day.
    """

    notification_time_of_day: typing_extensions.Annotated[
        typing.Optional[GoogleTypeTimeOfDay],
        FieldMetadata(alias="notificationTimeOfDay"),
        pydantic.Field(
            alias="notificationTimeOfDay",
            description="Time of day that notification is sent to user. This is local to the user's device.",
        ),
    ] = None
    """
    Time of day that notification is sent to user. This is local to the user's device.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
