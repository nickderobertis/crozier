

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .evidence_entry_kind import EvidenceEntryKind


class EvidenceEntry(UniversalBaseModel):
    """
    One immutable entry in a scope evidence chain, as a reader admits it: a historical body without the block 2.7 members and a new-writer body alike. The new-writer schema, evidence-entry-writer, requires them.
    """

    body: typing.Any
    connection_id: str
    entry_hash: str
    kind: EvidenceEntryKind
    preimage_version: str
    previous_hash: typing.Optional[str] = None
    principal: typing.Any
    recorded_at: dt.datetime
    scope: str
    sequence: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
