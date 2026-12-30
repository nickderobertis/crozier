

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .run_history_response_api_version import RunHistoryResponseApiVersion
from .run_permission_decision import RunPermissionDecision
from .thread_metadata import ThreadMetadata
from .thread_state_snapshot import ThreadStateSnapshot
from .transcript_availability import TranscriptAvailability


class RunHistoryResponse(UniversalBaseModel):
    """
    The full read of one run, including terminal and archived ones.

    Deliberately distinct from run-status, which is the BOUNDED recovery
    snapshot an engine reconciles from. This is the wide read - transcript,
    agents, plan, pending answers, and the run's metadata - for a consumer that
    wants the whole record rather than the authority fields.

    The state snapshot is embedded by reference rather than restated field by
    field, so the two cannot drift apart as the snapshot evolves.

    The transcript is the one part of the record this verb cannot always
    deliver, because it lives only in the checkpoint. ``transcript_available``
    and ``transcript_status`` say so outright, so ``state.messages`` is never
    read as "this run had no conversation" when the truth is that its
    conversation could not be read. They are the transcript's counterpart to the
    snapshot's own ``snapshot_complete`` / ``degraded_reasons`` pairing.

    ``permission_decisions`` is the settled counterpart to the snapshot's PENDING
    permissions. A gate leaves the pending list the moment it is answered or the
    run ends, so without this the record of a decision a human actually made was
    durable in the audit log and readable nowhere - a run could be reviewed whole
    with no trace that anyone had approved anything.
    """

    api_version: typing.Optional[RunHistoryResponseApiVersion] = None
    run_id: str
    state: ThreadStateSnapshot
    metadata: typing.Optional[ThreadMetadata] = None
    transcript_available: bool
    transcript_status: TranscriptAvailability
    permission_decisions: typing.Optional[typing.List[RunPermissionDecision]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
