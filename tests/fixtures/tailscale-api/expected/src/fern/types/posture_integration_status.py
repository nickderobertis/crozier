

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PostureIntegrationStatus(UniversalBaseModel):
    """
    Most recent status for this integration.
    """

    last_sync: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastSync"),
        pydantic.Field(
            alias="lastSync",
            description="Timestamp of the last synchronization with the device posture provider, in RFC 3339 format.",
        ),
    ] = None
    """
    Timestamp of the last synchronization with the device posture provider, in RFC 3339 format.
    """

    error: typing.Optional[str] = pydantic.Field(default=None)
    """
    If the last synchronization failed, this shows the error message associated with the failed synchronization.
    """

    provider_host_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="providerHostCount"),
        pydantic.Field(alias="providerHostCount", description="The number of devices known to the provider."),
    ] = None
    """
    The number of devices known to the provider.
    """

    matched_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="matchedCount"),
        pydantic.Field(
            alias="matchedCount", description="The number of Tailscale nodes that were matched with provider."
        ),
    ] = None
    """
    The number of Tailscale nodes that were matched with provider.
    """

    possible_matched_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="possibleMatchedCount"),
        pydantic.Field(
            alias="possibleMatchedCount", description="The number of Tailscale nodes with identifiers for matching."
        ),
    ] = None
    """
    The number of Tailscale nodes with identifiers for matching.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
