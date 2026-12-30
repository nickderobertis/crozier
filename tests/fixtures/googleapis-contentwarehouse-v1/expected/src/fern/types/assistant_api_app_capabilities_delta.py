

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_app_integrations_settings import AssistantApiAppIntegrationsSettings
from .assistant_api_core_types_provider_delta import AssistantApiCoreTypesProviderDelta


class AssistantApiAppCapabilitiesDelta(UniversalBaseModel):
    """
    Used to describe the incremental change of app capabilities of the device installed apps reported to the server.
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

    provider_delta: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesProviderDelta],
        FieldMetadata(alias="providerDelta"),
        pydantic.Field(alias="providerDelta", description="The installed app of the provider."),
    ] = None
    """
    The installed app of the provider.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
