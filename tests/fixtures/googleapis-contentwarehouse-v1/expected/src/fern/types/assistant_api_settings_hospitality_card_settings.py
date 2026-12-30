

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_settings_hospitality_card_settings_card_config import (
    AssistantApiSettingsHospitalityCardSettingsCardConfig,
)
from .assistant_api_settings_hospitality_card_settings_you_tube_card_config import (
    AssistantApiSettingsHospitalityCardSettingsYouTubeCardConfig,
)


class AssistantApiSettingsHospitalityCardSettings(UniversalBaseModel):
    card_config: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantApiSettingsHospitalityCardSettingsCardConfig]],
        FieldMetadata(alias="cardConfig"),
        pydantic.Field(alias="cardConfig", description="Config for Hospitality UI modules."),
    ] = None
    """
    Config for Hospitality UI modules.
    """

    show_media_tap_gesture_tutorial: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="showMediaTapGestureTutorial"),
        pydantic.Field(alias="showMediaTapGestureTutorial", description="Toggle media tap gesture tutorial card."),
    ] = None
    """
    Toggle media tap gesture tutorial card.
    """

    show_photo_swipe_gesture_tutorial: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="showPhotoSwipeGestureTutorial"),
        pydantic.Field(alias="showPhotoSwipeGestureTutorial", description="Toggle photo swipe gesture tutorial card."),
    ] = None
    """
    Toggle photo swipe gesture tutorial card.
    """

    youtube_card_config: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantApiSettingsHospitalityCardSettingsYouTubeCardConfig]],
        FieldMetadata(alias="youtubeCardConfig"),
        pydantic.Field(alias="youtubeCardConfig", description="Config for YouTube video cards."),
    ] = None
    """
    Config for YouTube video cards.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
