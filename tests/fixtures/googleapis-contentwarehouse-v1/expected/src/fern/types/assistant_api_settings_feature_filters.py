

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_settings_communications_filter import AssistantApiSettingsCommunicationsFilter
from .assistant_api_settings_music_filter import AssistantApiSettingsMusicFilter
from .assistant_api_settings_news_filter import AssistantApiSettingsNewsFilter
from .assistant_api_settings_podcast_filter import AssistantApiSettingsPodcastFilter
from .assistant_api_settings_search_filter import AssistantApiSettingsSearchFilter
from .assistant_api_settings_third_party_apps_filter import AssistantApiSettingsThirdPartyAppsFilter
from .assistant_api_settings_video_filter import AssistantApiSettingsVideoFilter
from .assistant_api_settings_webview_filter import AssistantApiSettingsWebviewFilter


class AssistantApiSettingsFeatureFilters(UniversalBaseModel):
    """
    Specification of which assistant features are allowed for a particular device or user account.
    """

    communications_filter: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsCommunicationsFilter],
        FieldMetadata(alias="communicationsFilter"),
        pydantic.Field(alias="communicationsFilter"),
    ] = None
    music_filter: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsMusicFilter],
        FieldMetadata(alias="musicFilter"),
        pydantic.Field(alias="musicFilter"),
    ] = None
    news_filter: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsNewsFilter],
        FieldMetadata(alias="newsFilter"),
        pydantic.Field(alias="newsFilter"),
    ] = None
    podcast_filter: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsPodcastFilter],
        FieldMetadata(alias="podcastFilter"),
        pydantic.Field(alias="podcastFilter"),
    ] = None
    search_filter: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsSearchFilter],
        FieldMetadata(alias="searchFilter"),
        pydantic.Field(alias="searchFilter"),
    ] = None
    third_party_apps_filter: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsThirdPartyAppsFilter],
        FieldMetadata(alias="thirdPartyAppsFilter"),
        pydantic.Field(alias="thirdPartyAppsFilter"),
    ] = None
    video_filter: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsVideoFilter],
        FieldMetadata(alias="videoFilter"),
        pydantic.Field(alias="videoFilter"),
    ] = None
    webview_filter: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsWebviewFilter],
        FieldMetadata(alias="webviewFilter"),
        pydantic.Field(alias="webviewFilter"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
