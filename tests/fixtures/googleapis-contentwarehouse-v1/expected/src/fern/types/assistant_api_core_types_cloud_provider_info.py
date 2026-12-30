

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_core_types_cloud_provider_info_agent_style import AssistantApiCoreTypesCloudProviderInfoAgentStyle


class AssistantApiCoreTypesCloudProviderInfo(UniversalBaseModel):
    """
    The third party provider information.
    """

    agent_style: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesCloudProviderInfoAgentStyle],
        FieldMetadata(alias="agentStyle"),
        pydantic.Field(alias="agentStyle"),
    ] = None
    directory_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="directoryUrl"),
        pydantic.Field(
            alias="directoryUrl",
            description="URL to a directory page about the third party agent in Assistant HQ. This is a universal (https) URL that may be handled natively by clients to show HQ or launch to the HQ directory web page.",
        ),
    ] = None
    """
    URL to a directory page about the third party agent in Assistant HQ. This is a universal (https) URL that may be handled natively by clients to show HQ or launch to the HQ directory web page.
    """

    logo_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="logoUrl"),
        pydantic.Field(alias="logoUrl", description="The logo url for the third party provider."),
    ] = None
    """
    The logo url for the third party provider.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The user visible name of the cloud provider, which may be used for example in the chat header during a conversation with the third party.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
