

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class NodeEventEnvelope(UniversalBaseModel):
    """
    Signed node event. Structure mirrors NIP-01 Nostr events but uses froglet-specific kinds and is signed with the node's BIP340 Schnorr key.
    """

    id: str = pydantic.Field()
    """
    Hex SHA-256 event ID computed over the canonical event fields.
    """

    pubkey: str = pydantic.Field()
    """
    Hex x-only secp256k1 public key of the signing node.
    """

    created_at: int
    kind: str = pydantic.Field()
    """
    Event kind string (e.g. `froglet.deal.created`).
    """

    tags: typing.List[typing.List[str]]
    content: str = pydantic.Field()
    """
    Event content (often a JSON-serialized payload).
    """

    sig: str = pydantic.Field()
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
