

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_settings_notification_profile_allo_notification_profile import (
    AssistantApiSettingsNotificationProfileAlloNotificationProfile,
)


class AssistantApiSettingsNotificationProfile(UniversalBaseModel):
    allo_notification_profile: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsNotificationProfileAlloNotificationProfile],
        FieldMetadata(alias="alloNotificationProfile"),
        pydantic.Field(
            alias="alloNotificationProfile", description="Each device can have only one type of notification profile."
        ),
    ] = None
    """
    Each device can have only one type of notification profile.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
