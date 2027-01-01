

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .dupe_decision import DupeDecision
from .dupe_match_projection import DupeMatchProjection
from .dupe_search_evidence import DupeSearchEvidence
from .required_action import RequiredAction
from .stage_status import StageStatus
from .tracker_duplicate_criteria import TrackerDuplicateCriteria
from .tracker_id import TrackerId
from .workflow_failure import WorkflowFailure
from .workflow_fingerprint import WorkflowFingerprint


class TrackerDupeAssessment(UniversalBaseModel):
    checked_at: typing_extensions.Annotated[str, FieldMetadata(alias="checkedAt"), pydantic.Field(alias="checkedAt")]
    criteria: TrackerDuplicateCriteria
    criteria_fingerprint: typing_extensions.Annotated[
        WorkflowFingerprint, FieldMetadata(alias="criteriaFingerprint"), pydantic.Field(alias="criteriaFingerprint")
    ]
    decision: DupeDecision
    evidence_fingerprint: typing_extensions.Annotated[
        typing.Optional[WorkflowFingerprint],
        FieldMetadata(alias="evidenceFingerprint"),
        pydantic.Field(alias="evidenceFingerprint"),
    ] = None
    failures: typing.Optional[typing.List[WorkflowFailure]] = None
    fresh_until: typing_extensions.Annotated[str, FieldMetadata(alias="freshUntil"), pydantic.Field(alias="freshUntil")]
    matches: typing.Optional[typing.List[DupeMatchProjection]] = None
    policy_fingerprint: typing_extensions.Annotated[
        WorkflowFingerprint, FieldMetadata(alias="policyFingerprint"), pydantic.Field(alias="policyFingerprint")
    ]
    policy_id: typing_extensions.Annotated[str, FieldMetadata(alias="policyId"), pydantic.Field(alias="policyId")]
    projection_fingerprint: typing_extensions.Annotated[
        WorkflowFingerprint, FieldMetadata(alias="projectionFingerprint"), pydantic.Field(alias="projectionFingerprint")
    ]
    required_actions: typing_extensions.Annotated[
        typing.Optional[typing.List[RequiredAction]],
        FieldMetadata(alias="requiredActions"),
        pydantic.Field(alias="requiredActions"),
    ] = None
    search: DupeSearchEvidence
    search_fingerprint: typing_extensions.Annotated[
        WorkflowFingerprint, FieldMetadata(alias="searchFingerprint"), pydantic.Field(alias="searchFingerprint")
    ]
    status: StageStatus
    target_fingerprint: typing_extensions.Annotated[
        WorkflowFingerprint, FieldMetadata(alias="targetFingerprint"), pydantic.Field(alias="targetFingerprint")
    ]
    tracker_id: typing_extensions.Annotated[
        TrackerId, FieldMetadata(alias="trackerId"), pydantic.Field(alias="trackerId")
    ]
    upload_release_name: typing_extensions.Annotated[
        str, FieldMetadata(alias="uploadReleaseName"), pydantic.Field(alias="uploadReleaseName")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
