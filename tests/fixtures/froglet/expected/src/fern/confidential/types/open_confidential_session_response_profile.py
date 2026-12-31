

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.confidential_profile_payload import ConfidentialProfilePayload


class OpenConfidentialSessionResponseProfile(UniversalBaseModel):
    payload: ConfidentialProfilePayload
    artifact_type: str = pydantic.Field()
    """
    Kind discriminator. One of `descriptor`, `offer`, `quote`, `deal`, `receipt`, `curated_list`, `confidential_profile`, `confidential_session`, `invoice_bundle`.
    """

    schema_version: str = pydantic.Field()
    """
    Always `froglet/v1` for the current protocol revision.
    """

    signer: str = pydantic.Field()
    """
    Hex-encoded 32-byte x-only secp256k1 public key of the signing node.
    """

    created_at: int = pydantic.Field()
    """
    Unix timestamp (seconds) when the artifact was signed.
    """

    payload_hash: str = pydantic.Field()
    """
    SHA-256 hex digest of the canonical JSON payload.
    """

    hash: typing.Optional[str] = pydantic.Field(default=None)
    """
    SHA-256 hex digest of the canonical signing bytes. Serves as the global artifact identifier.
    """

    signature: str = pydantic.Field()
    """
    BIP340 Schnorr signature (hex) over the canonical signing bytes.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
