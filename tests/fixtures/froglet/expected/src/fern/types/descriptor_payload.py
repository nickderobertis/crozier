

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .descriptor_payload_capabilities import DescriptorPayloadCapabilities
from .linked_identity import LinkedIdentity
from .transport_endpoint import TransportEndpoint


class DescriptorPayload(UniversalBaseModel):
    """
    Payload carried inside a `descriptor` SignedArtifact. Describes the provider's identity, transport endpoints, and declared capabilities.
    """

    provider_id: str = pydantic.Field()
    """
    Stable identifier for this provider (hex public key).
    """

    descriptor_seq: typing.Optional[int] = pydantic.Field(default=None)
    """
    Monotonically increasing descriptor sequence number.
    """

    protocol_version: str
    expires_at: typing.Optional[int] = pydantic.Field(default=None)
    """
    Optional Unix timestamp after which this descriptor should be refreshed.
    """

    linked_identities: typing.Optional[typing.List[LinkedIdentity]] = pydantic.Field(default=None)
    """
    External identities linked to this provider (e.g. Nostr pubkey).
    """

    transport_endpoints: typing.Optional[typing.List[TransportEndpoint]] = pydantic.Field(default=None)
    """
    Reachable transport endpoints for this provider.
    """

    capabilities: DescriptorPayloadCapabilities = pydantic.Field()
    """
    Declared service and execution capabilities.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
