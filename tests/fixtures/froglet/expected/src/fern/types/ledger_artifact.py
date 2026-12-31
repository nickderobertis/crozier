

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .signed_artifact import SignedArtifact


class LedgerArtifact(UniversalBaseModel):
    """
    A single entry in the artifact feed, including its full document.
    """

    cursor: int = pydantic.Field()
    """
    Opaque pagination cursor (monotonically increasing feed sequence).
    """

    hash: str = pydantic.Field()
    """
    SHA-256 artifact hash, used as the artifact identifier.
    """

    payload_hash: str
    kind: str
    actor_id: str
    created_at: int
    document: SignedArtifact

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
