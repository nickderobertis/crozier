

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_actions_customized_notification_button import QualityActionsCustomizedNotificationButton
from .quality_actions_customized_notification_payload import QualityActionsCustomizedNotificationPayload
from .quality_actions_customized_notification_surface_type import QualityActionsCustomizedNotificationSurfaceType


class QualityActionsCustomizedNotification(UniversalBaseModel):
    buttons: typing.Optional[typing.List[QualityActionsCustomizedNotificationButton]] = pydantic.Field(default=None)
    """
    Buttons on the notification
    """

    surface_type: typing_extensions.Annotated[
        typing.Optional[QualityActionsCustomizedNotificationSurfaceType],
        FieldMetadata(alias="surfaceType"),
        pydantic.Field(alias="surfaceType", description="Surface type for the notification"),
    ] = None
    """
    Surface type for the notification
    """

    tap_action: typing_extensions.Annotated[
        typing.Optional[QualityActionsCustomizedNotificationPayload],
        FieldMetadata(alias="tapAction"),
        pydantic.Field(
            alias="tapAction",
            description="Tap action on the notification body. This overwrites the default tap action on reminder trigger notification (which on mobile, is the reminders hub page).",
        ),
    ] = None
    """
    Tap action on the notification body. This overwrites the default tap action on reminder trigger notification (which on mobile, is the reminders hub page).
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    Notification text
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
