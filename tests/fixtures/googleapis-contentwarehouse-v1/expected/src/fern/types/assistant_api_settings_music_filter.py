

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_settings_music_filter_available_providers_item import (
    AssistantApiSettingsMusicFilterAvailableProvidersItem,
)
from .assistant_api_settings_music_filter_provider_filter_state import (
    AssistantApiSettingsMusicFilterProviderFilterState,
)
from .assistant_api_settings_music_filter_state import AssistantApiSettingsMusicFilterState
from .assistant_api_settings_music_filter_whitelisted_providers_item import (
    AssistantApiSettingsMusicFilterWhitelistedProvidersItem,
)


class AssistantApiSettingsMusicFilter(UniversalBaseModel):
    """
    Specification of which music features can be used.
    """

    available_providers: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantApiSettingsMusicFilterAvailableProvidersItem]],
        FieldMetadata(alias="availableProviders"),
        pydantic.Field(
            alias="availableProviders", description="Providers available at the time user updated settings."
        ),
    ] = None
    """
    Providers available at the time user updated settings.
    """

    provider_filter_state: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsMusicFilterProviderFilterState],
        FieldMetadata(alias="providerFilterState"),
        pydantic.Field(alias="providerFilterState", description="Represents the state for the music provider filter."),
    ] = None
    """
    Represents the state for the music provider filter.
    """

    state: typing.Optional[AssistantApiSettingsMusicFilterState] = None
    whitelisted_providers: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantApiSettingsMusicFilterWhitelistedProvidersItem]],
        FieldMetadata(alias="whitelistedProviders"),
        pydantic.Field(alias="whitelistedProviders", description="Contains the list of whitelisted music providers."),
    ] = None
    """
    Contains the list of whitelisted music providers.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
