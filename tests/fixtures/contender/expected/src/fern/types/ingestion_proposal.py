

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .evidence import Evidence
from .ingest_relationship import IngestRelationship
from .ingest_unit_kind import IngestUnitKind
from .proposal_content import ProposalContent
from .proposal_decision import ProposalDecision
from .proposal_status import ProposalStatus


class IngestionProposal(UniversalBaseModel):
    """
    One reviewable change, anchored to a stable server-minted `proposalId` (invariant 7).

    `version` is the optimistic-lock token a decide call echoes as `baseVersion`. `appliedMasterId`
    records the master id minted when an accepted proposal was applied. The reconciliation envelope
    (`relationship` / `targetWorkId` / `targetLabel` / `currentValue` / `decision`) is
    **server-owned and immutable** — `edited` carries only owner content edits, so an owner can
    never re-target an enrich or correction (invariant 2). All five default, so pre-PR-E stored
    payloads load unchanged.
    """

    applied_master_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="appliedMasterId"), pydantic.Field(alias="appliedMasterId")
    ] = None
    content: ProposalContent
    current_value: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="currentValue"), pydantic.Field(alias="currentValue")
    ] = None
    decision: typing.Optional[ProposalDecision] = None
    edited: typing.Optional[ProposalContent] = None
    evidence: Evidence
    proposal_id: typing_extensions.Annotated[str, FieldMetadata(alias="proposalId"), pydantic.Field(alias="proposalId")]
    relationship: typing.Optional[IngestRelationship] = None
    status: ProposalStatus
    summary: str
    target_label: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="targetLabel"), pydantic.Field(alias="targetLabel")
    ] = None
    target_work_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="targetWorkId"), pydantic.Field(alias="targetWorkId")
    ] = None
    unit_kind: typing_extensions.Annotated[
        IngestUnitKind, FieldMetadata(alias="unitKind"), pydantic.Field(alias="unitKind")
    ]
    version: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
