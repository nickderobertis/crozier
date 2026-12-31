

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .evidence_entry_writer_kind import EvidenceEntryWriterKind


class EvidenceEntryWriter(UniversalBaseModel):
    """
    One immutable entry as a writer of the durable decision lifecycle records it: an effect body carries the decision's reason, rule, digest, correlation and its source, principal references, evaluation recipe and store position. A reader validates against evidence-entry, which also admits the historical shape (article 13).
    """

    body: typing.Any
    connection_id: str
    entry_hash: str
    kind: EvidenceEntryWriterKind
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
