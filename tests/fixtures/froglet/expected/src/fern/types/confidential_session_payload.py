

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ConfidentialSessionPayload(UniversalBaseModel):
    """
    TEE session payload. Binds a requester public key to a provider TEE session, enabling encrypted input/output exchange.
    """

    provider_id: str
    requester_id: str
    session_id: str
    confidential_profile_hash: str
    allowed_workload_kind: str
    execution_mode: str
    attestation_platform: str
    measurement: str
    attestation_evidence_hash: str
    key_release_policy_hash: str
    session_public_key: str = pydantic.Field()
    """
    Ephemeral public key for this session (curve25519 hex).
    """

    requester_public_key: str = pydantic.Field()
    """
    Requester-provided curve25519 public key for response encryption.
    """

    encryption_algorithm: str
    expires_at: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
