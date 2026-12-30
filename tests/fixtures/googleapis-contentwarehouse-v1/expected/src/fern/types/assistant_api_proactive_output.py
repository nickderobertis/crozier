

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_proactive_output_android_tv_assistant_settings_source import (
    AssistantApiProactiveOutputAndroidTvAssistantSettingsSource,
)
from .assistant_api_proactive_output_health_and_fitness_proactive import (
    AssistantApiProactiveOutputHealthAndFitnessProactive,
)
from .assistant_api_proactive_output_photos_proactive import AssistantApiProactiveOutputPhotosProactive
from .assistant_api_proactive_output_user_match_proactive import AssistantApiProactiveOutputUserMatchProactive


class AssistantApiProactiveOutput(UniversalBaseModel):
    """
    Next ID: 7
    """

    allow_all_personal_data: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowAllPersonalData"),
        pydantic.Field(
            alias="allowAllPersonalData",
            description="Allows displaying all personal data on proactive surfaces with no face match capability.",
        ),
    ] = None
    """
    Allows displaying all personal data on proactive surfaces with no face match capability.
    """

    android_tv_assistant_settings_source: typing_extensions.Annotated[
        typing.Optional[AssistantApiProactiveOutputAndroidTvAssistantSettingsSource],
        FieldMetadata(alias="androidTvAssistantSettingsSource"),
        pydantic.Field(
            alias="androidTvAssistantSettingsSource",
            description="For ANDROID_TV devices, the location that this setting was last changed from. Note: this structure allows to extend to more per-vertical bits in the future.",
        ),
    ] = None
    """
    For ANDROID_TV devices, the location that this setting was last changed from. Note: this structure allows to extend to more per-vertical bits in the future.
    """

    health_and_fitness_proactive: typing_extensions.Annotated[
        typing.Optional[AssistantApiProactiveOutputHealthAndFitnessProactive],
        FieldMetadata(alias="healthAndFitnessProactive"),
        pydantic.Field(
            alias="healthAndFitnessProactive",
            description="Allows displaying Health and Fitness content on proactive surfaces. This is a sub bit of the device-wide PR bit - the device-wide PR bit must be enabled AND this vertical sub bit must be enabled for H&F content to be shown. This bit will be available on all surfaces that have the proactive-bit enabled. If the proactive-bit is not enabled, then we do not show health and fitness content at all (or even allow access to this setting).",
        ),
    ] = None
    """
    Allows displaying Health and Fitness content on proactive surfaces. This is a sub bit of the device-wide PR bit - the device-wide PR bit must be enabled AND this vertical sub bit must be enabled for H&F content to be shown. This bit will be available on all surfaces that have the proactive-bit enabled. If the proactive-bit is not enabled, then we do not show health and fitness content at all (or even allow access to this setting).
    """

    photos_proactive: typing_extensions.Annotated[
        typing.Optional[AssistantApiProactiveOutputPhotosProactive],
        FieldMetadata(alias="photosProactive"),
        pydantic.Field(
            alias="photosProactive",
            description="Allows displaying photos content on Dragonglass proactive surfaces. This is a sub bit of the device-wide PR bit - the device-wide PR bit must be enabled AND this vertical sub bit must be enabled for photos content to be shown on Dragonglass surfaces. This bit will be available on all Dragonglass surfaces that have the proactive-bit enabled. If the proactive-bit is not enabled or it's not a Dragonglass surface, then we do not show proactive photos content at all, nor allow access to this setting. See go/opa-photos-sg-settings for more details.",
        ),
    ] = None
    """
    Allows displaying photos content on Dragonglass proactive surfaces. This is a sub bit of the device-wide PR bit - the device-wide PR bit must be enabled AND this vertical sub bit must be enabled for photos content to be shown on Dragonglass surfaces. This bit will be available on all Dragonglass surfaces that have the proactive-bit enabled. If the proactive-bit is not enabled or it's not a Dragonglass surface, then we do not show proactive photos content at all, nor allow access to this setting. See go/opa-photos-sg-settings for more details.
    """

    user_match_proactive: typing_extensions.Annotated[
        typing.Optional[AssistantApiProactiveOutputUserMatchProactive],
        FieldMetadata(alias="userMatchProactive"),
        pydantic.Field(
            alias="userMatchProactive",
            description="Settings for displaying personal data on proactive surfaces with face match capability.",
        ),
    ] = None
    """
    Settings for displaying personal data on proactive surfaces with face match capability.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
