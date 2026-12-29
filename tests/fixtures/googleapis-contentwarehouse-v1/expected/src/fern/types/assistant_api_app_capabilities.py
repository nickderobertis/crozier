

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_app_integrations_settings import AssistantApiAppIntegrationsSettings
from .assistant_api_core_types_provider import AssistantApiCoreTypesProvider


class AssistantApiAppCapabilities(UniversalBaseModel):
    """
    Used to describe app capabilities of the device installed apps reported to the server.
    """

    allowlisted_for_media_fulfillment: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowlistedForMediaFulfillment"),
        pydantic.Field(
            alias="allowlistedForMediaFulfillment",
            description="Indicates whether the provider is compatible for media fulfillment on this surface. For example, Amazon Music isn't compatible with the driving mode.",
        ),
    ] = None
    """
    Indicates whether the provider is compatible for media fulfillment on this surface. For example, Amazon Music isn't compatible with the driving mode.
    """

    app_integrations_settings: typing_extensions.Annotated[
        typing.Optional[AssistantApiAppIntegrationsSettings],
        FieldMetadata(alias="appIntegrationsSettings"),
        pydantic.Field(
            alias="appIntegrationsSettings",
            description="Currently unused. Will be used in the future when integrating with incremental app capabilities.",
        ),
    ] = None
    """
    Currently unused. Will be used in the future when integrating with incremental app capabilities.
    """

    disabled_system_app: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="disabledSystemApp"),
        pydantic.Field(alias="disabledSystemApp", description="This system app is disabled in settings."),
    ] = None
    """
    This system app is disabled in settings.
    """

    provider: typing.Optional[AssistantApiCoreTypesProvider] = pydantic.Field(default=None)
    """
    The installed app of the provider.
    """

    routable_to_provider_cloud: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="routableToProviderCloud"),
        pydantic.Field(
            alias="routableToProviderCloud",
            description="This provider has integrated its cloud backend with Google, and Google can route the user queries to the provider's cloud.",
        ),
    ] = None
    """
    This provider has integrated its cloud backend with Google, and Google can route the user queries to the provider's cloud.
    """

    searchable_on_device: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="searchableOnDevice"),
        pydantic.Field(
            alias="searchableOnDevice",
            description="This provider has an app that supports on-device search through the provider's own inventory.",
        ),
    ] = None
    """
    This provider has an app that supports on-device search through the provider's own inventory.
    """

    searchable_on_server: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="searchableOnServer"),
        pydantic.Field(
            alias="searchableOnServer",
            description="This provider has integrated its content with Google, and Google has enabled to serve its content as a server-side solution.",
        ),
    ] = None
    """
    This provider has integrated its content with Google, and Google has enabled to serve its content as a server-side solution.
    """

    supports3p_podcast_playback: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="supports3pPodcastPlayback"),
        pydantic.Field(
            alias="supports3pPodcastPlayback",
            description="Indicates whether the provider supports playback of 3P(externally hosted) podcasts.",
        ),
    ] = None
    """
    Indicates whether the provider supports playback of 3P(externally hosted) podcasts.
    """

    supports_screenless_initiation: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="supportsScreenlessInitiation"),
        pydantic.Field(
            alias="supportsScreenlessInitiation",
            description="This provider has an app that supports starting new media playback when there is no screen (e.g. by integrating with the Bisto SDK).",
        ),
    ] = None
    """
    This provider has an app that supports starting new media playback when there is no screen (e.g. by integrating with the Bisto SDK).
    """

    whitelisted_for_annotation: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="whitelistedForAnnotation"),
        pydantic.Field(
            alias="whitelistedForAnnotation",
            description="This provider is an app which should be used for query annotations. This is useful for apps which may not be already indexed by Google or are client specific.",
        ),
    ] = None
    """
    This provider is an app which should be used for query annotations. This is useful for apps which may not be already indexed by Google or are client specific.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
