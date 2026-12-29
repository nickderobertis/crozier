

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_settings_video_filter_autoplay_toggle_state import (
    AssistantApiSettingsVideoFilterAutoplayToggleState,
)
from .assistant_api_settings_video_filter_available_providers_item import (
    AssistantApiSettingsVideoFilterAvailableProvidersItem,
)
from .assistant_api_settings_video_filter_provider_filter_state import (
    AssistantApiSettingsVideoFilterProviderFilterState,
)
from .assistant_api_settings_video_filter_state import AssistantApiSettingsVideoFilterState
from .assistant_api_settings_video_filter_whitelisted_providers_item import (
    AssistantApiSettingsVideoFilterWhitelistedProvidersItem,
)


class AssistantApiSettingsVideoFilter(UniversalBaseModel):
    """
    Specification of which video features can be used.
    """

    autoplay_toggle_state: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsVideoFilterAutoplayToggleState],
        FieldMetadata(alias="autoplayToggleState"),
        pydantic.Field(
            alias="autoplayToggleState",
            description="State that indicates whether autoplay is enabled for youtube videos.",
        ),
    ] = None
    """
    State that indicates whether autoplay is enabled for youtube videos.
    """

    available_providers: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantApiSettingsVideoFilterAvailableProvidersItem]],
        FieldMetadata(alias="availableProviders"),
        pydantic.Field(
            alias="availableProviders", description="Providers available at the time user updated settings."
        ),
    ] = None
    """
    Providers available at the time user updated settings.
    """

    provider_filter_state: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsVideoFilterProviderFilterState],
        FieldMetadata(alias="providerFilterState"),
        pydantic.Field(alias="providerFilterState", description="Represents the state for the video provider filter."),
    ] = None
    """
    Represents the state for the video provider filter.
    """

    state: typing.Optional[AssistantApiSettingsVideoFilterState] = None
    whitelisted_providers: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantApiSettingsVideoFilterWhitelistedProvidersItem]],
        FieldMetadata(alias="whitelistedProviders"),
        pydantic.Field(alias="whitelistedProviders", description="Contains the list of whitelisted video providers."),
    ] = None
    """
    Contains the list of whitelisted video providers.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
