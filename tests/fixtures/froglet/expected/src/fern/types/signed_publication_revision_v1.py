

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .publication_revision_payload_v1 import PublicationRevisionPayloadV1


class SignedPublicationRevisionV1(UniversalBaseModel):
    """
    Provider-signed, immutable application-layer statement binding an existing signed offer to executable bytes, resolved limits, typed price terms, and successful local verification. It is deliberately not a Kernel artifact.
    """

    revision_hash: str = pydantic.Field()
    """
    SHA-256 of the canonical JSON payload bytes.
    """

    signer_pubkey: str
    signature: str = pydantic.Field()
    """
    Hex BIP340 Schnorr signature over the v1 domain-separated payload.
    """

    payload: PublicationRevisionPayloadV1

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
