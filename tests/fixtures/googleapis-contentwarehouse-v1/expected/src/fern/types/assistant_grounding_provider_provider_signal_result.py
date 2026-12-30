

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_context_provider_selection_result import AssistantContextProviderSelectionResult
from .assistant_grounding_provider_provider_signal_result_provider_type_signal import (
    AssistantGroundingProviderProviderSignalResultProviderTypeSignal,
)


class AssistantGroundingProviderProviderSignalResult(UniversalBaseModel):
    """
    Message containing the processed provider signals. This message is consumed by systems outside of the Provider GP, such as the HGR. For use of provider signals within the Provider GP, please refer to the CTF-governed PackedProviderSignals defined in: cs/google3/assistant/context/proto/packed_provider_signals.proto;rcl=486224300;l=68
    """

    is_default_provider: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isDefaultProvider"),
        pydantic.Field(
            alias="isDefaultProvider",
            description="Whether the provider is the default provider for the BII and entity type. Also known as the 'preferred_provider'.",
        ),
    ] = None
    """
    Whether the provider is the default provider for the BII and entity type. Also known as the 'preferred_provider'.
    """

    is_foreground_provider: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isForegroundProvider"),
        pydantic.Field(
            alias="isForegroundProvider",
            description="Whether the provider is currently open in the foreground on the device.",
        ),
    ] = None
    """
    Whether the provider is currently open in the foreground on the device.
    """

    is_in_app_provider: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isInAppProvider"),
        pydantic.Field(
            alias="isInAppProvider",
            description="Indicates that fulfillment on this provider will happen within the provider app",
        ),
    ] = None
    """
    Indicates that fulfillment on this provider will happen within the provider app
    """

    is_installed: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isInstalled"),
        pydantic.Field(
            alias="isInstalled",
            description="Whether the provider is installed, or otherwise reachable, from the device.",
        ),
    ] = None
    """
    Whether the provider is installed, or otherwise reachable, from the device.
    """

    is_last_used_provider: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isLastUsedProvider"),
        pydantic.Field(
            alias="isLastUsedProvider",
            description="Whether the provider was the last-used provider for this intent on the device. Also known as the 'sticky_provider'.",
        ),
    ] = None
    """
    Whether the provider was the last-used provider for this intent on the device. Also known as the 'sticky_provider'.
    """

    is_query_restricted_provider: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isQueryRestrictedProvider"),
        pydantic.Field(
            alias="isQueryRestrictedProvider", description="Whether the provider was specified by the query."
        ),
    ] = None
    """
    Whether the provider was specified by the query.
    """

    provider_selection_result: typing_extensions.Annotated[
        typing.Optional[AssistantContextProviderSelectionResult],
        FieldMetadata(alias="providerSelectionResult"),
        pydantic.Field(
            alias="providerSelectionResult",
            description="The result of running provider-selection on the provider candidate. This is populated by the Signal Extractor after the PSL has been run.",
        ),
    ] = None
    """
    The result of running provider-selection on the provider candidate. This is populated by the Signal Extractor after the PSL has been run.
    """

    provider_type_signal: typing_extensions.Annotated[
        typing.Optional[AssistantGroundingProviderProviderSignalResultProviderTypeSignal],
        FieldMetadata(alias="providerTypeSignal"),
        pydantic.Field(
            alias="providerTypeSignal",
            description='Contains the "fulfillment type" of provider eg whether it\'s 0p or System API provider.',
        ),
    ] = None
    """
    Contains the "fulfillment type" of provider eg whether it's 0p or System API provider.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
