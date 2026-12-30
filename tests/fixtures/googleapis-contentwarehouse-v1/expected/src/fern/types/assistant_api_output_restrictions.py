

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_guest_access_output import AssistantApiGuestAccessOutput
from .assistant_api_output_restrictions_google_photo_content import AssistantApiOutputRestrictionsGooglePhotoContent
from .assistant_api_output_restrictions_personal_data import AssistantApiOutputRestrictionsPersonalData
from .assistant_api_output_restrictions_proactive_notification_output import (
    AssistantApiOutputRestrictionsProactiveNotificationOutput,
)
from .assistant_api_output_restrictions_youtube_autoplay_restriction import (
    AssistantApiOutputRestrictionsYoutubeAutoplayRestriction,
)
from .assistant_api_output_restrictions_youtube_content import AssistantApiOutputRestrictionsYoutubeContent
from .assistant_api_output_restrictions_youtube_tv_content import AssistantApiOutputRestrictionsYoutubeTvContent
from .assistant_api_proactive_output import AssistantApiProactiveOutput


class AssistantApiOutputRestrictions(UniversalBaseModel):
    """
    These are user configurable permissions representing what the device is allowed to output. Next ID: 11
    """

    google_photo_content: typing_extensions.Annotated[
        typing.Optional[AssistantApiOutputRestrictionsGooglePhotoContent],
        FieldMetadata(alias="googlePhotoContent"),
        pydantic.Field(
            alias="googlePhotoContent", description="The type of Google Photo content which the device can output."
        ),
    ] = None
    """
    The type of Google Photo content which the device can output.
    """

    guest_access_output: typing_extensions.Annotated[
        typing.Optional[AssistantApiGuestAccessOutput],
        FieldMetadata(alias="guestAccessOutput"),
        pydantic.Field(alias="guestAccessOutput", description="Access settings for guests."),
    ] = None
    """
    Access settings for guests.
    """

    personal_data: typing_extensions.Annotated[
        typing.Optional[AssistantApiOutputRestrictionsPersonalData],
        FieldMetadata(alias="personalData"),
        pydantic.Field(
            alias="personalData",
            description="The level of personal data which the device can output. See go/personal-readout for detail.",
        ),
    ] = None
    """
    The level of personal data which the device can output. See go/personal-readout for detail.
    """

    proactive_notification_output: typing_extensions.Annotated[
        typing.Optional[AssistantApiOutputRestrictionsProactiveNotificationOutput],
        FieldMetadata(alias="proactiveNotificationOutput"),
        pydantic.Field(
            alias="proactiveNotificationOutput",
            description="This controls if the server can proactively send notification to users, and it does not affect scenarios that users ask for information. The notification may include TTS and lights. It could be only lights for chirp.",
        ),
    ] = None
    """
    This controls if the server can proactively send notification to users, and it does not affect scenarios that users ask for information. The notification may include TTS and lights. It could be only lights for chirp.
    """

    proactive_output: typing_extensions.Annotated[
        typing.Optional[AssistantApiProactiveOutput],
        FieldMetadata(alias="proactiveOutput"),
        pydantic.Field(
            alias="proactiveOutput",
            description="Restrictions on displaying and interacting with content on proactive surfaces (e.g. Dragonglass home screen). Note: NEVER access this field of OutputRestrictions directly, use the code in assistant/assistant_server/settings/device/device_settings_util.h instead.",
        ),
    ] = None
    """
    Restrictions on displaying and interacting with content on proactive surfaces (e.g. Dragonglass home screen). Note: NEVER access this field of OutputRestrictions directly, use the code in assistant/assistant_server/settings/device/device_settings_util.h instead.
    """

    youtube_autoplay_restriction: typing_extensions.Annotated[
        typing.Optional[AssistantApiOutputRestrictionsYoutubeAutoplayRestriction],
        FieldMetadata(alias="youtubeAutoplayRestriction"),
        pydantic.Field(
            alias="youtubeAutoplayRestriction",
            description="Whether YouTube autoplay is allowed for queries from the user to this device. See go/assistant-youtube-settings for details.",
        ),
    ] = None
    """
    Whether YouTube autoplay is allowed for queries from the user to this device. See go/assistant-youtube-settings for details.
    """

    youtube_content: typing_extensions.Annotated[
        typing.Optional[AssistantApiOutputRestrictionsYoutubeContent],
        FieldMetadata(alias="youtubeContent"),
        pydantic.Field(alias="youtubeContent", description="The type of YouTube content which the device can output."),
    ] = None
    """
    The type of YouTube content which the device can output.
    """

    youtube_tv_content: typing_extensions.Annotated[
        typing.Optional[AssistantApiOutputRestrictionsYoutubeTvContent],
        FieldMetadata(alias="youtubeTvContent"),
        pydantic.Field(
            alias="youtubeTvContent", description="The type of YouTube TV content which the device can output."
        ),
    ] = None
    """
    The type of YouTube TV content which the device can output.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
