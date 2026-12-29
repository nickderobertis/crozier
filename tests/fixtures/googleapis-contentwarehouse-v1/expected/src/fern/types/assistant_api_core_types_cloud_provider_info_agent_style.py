

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_core_types_cloud_provider_info_agent_style_header_theme import (
    AssistantApiCoreTypesCloudProviderInfoAgentStyleHeaderTheme,
)
from .assistant_api_core_types_governed_color import AssistantApiCoreTypesGovernedColor


class AssistantApiCoreTypesCloudProviderInfoAgentStyle(UniversalBaseModel):
    """
    The style customizations for the 3p agent.
    """

    background_color: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesGovernedColor],
        FieldMetadata(alias="backgroundColor"),
        pydantic.Field(
            alias="backgroundColor",
            description="The background color of the agent. Used if no background image is specified for the given display orientation, or if the provided background image does not fit.",
        ),
    ] = None
    """
    The background color of the agent. Used if no background image is specified for the given display orientation, or if the provided background image does not fit.
    """

    header_theme: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesCloudProviderInfoAgentStyleHeaderTheme],
        FieldMetadata(alias="headerTheme"),
        pydantic.Field(alias="headerTheme"),
    ] = None
    landscape_background_image_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="landscapeBackgroundImageUrl"),
        pydantic.Field(
            alias="landscapeBackgroundImageUrl",
            description="URL for the background image of the agent on landscape display.",
        ),
    ] = None
    """
    URL for the background image of the agent on landscape display.
    """

    logo_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="logoUrl"),
        pydantic.Field(
            alias="logoUrl",
            description="URL for the image containing the 3p logo. This can include logomark and logotype, or logotype only. If present, this can be used in place of the square logo contained in the top level logo_url field in CloudProviderInfo. See go/cards-logo-customization for details on applying this logo.",
        ),
    ] = None
    """
    URL for the image containing the 3p logo. This can include logomark and logotype, or logotype only. If present, this can be used in place of the square logo contained in the top level logo_url field in CloudProviderInfo. See go/cards-logo-customization for details on applying this logo.
    """

    mask_color: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesGovernedColor],
        FieldMetadata(alias="maskColor"),
        pydantic.Field(
            alias="maskColor",
            description="The color of the mask to apply to the background. See go/aog-cards-background-mask for details on applying this mask.",
        ),
    ] = None
    """
    The color of the mask to apply to the background. See go/aog-cards-background-mask for details on applying this mask.
    """

    portrait_background_image_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="portraitBackgroundImageUrl"),
        pydantic.Field(
            alias="portraitBackgroundImageUrl",
            description="URL for the background image of the agent on portrait display.",
        ),
    ] = None
    """
    URL for the background image of the agent on portrait display.
    """

    primary_color: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesGovernedColor],
        FieldMetadata(alias="primaryColor"),
        pydantic.Field(
            alias="primaryColor",
            description="The primary color of the agent. Used by the client to style the header and suggestion chips.",
        ),
    ] = None
    """
    The primary color of the agent. Used by the client to style the header and suggestion chips.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
