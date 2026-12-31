

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .dupe_assessment_ref import DupeAssessmentRef
from .required_action_id import RequiredActionId
from .tracker_id import TrackerId
from .workflow_fingerprint import WorkflowFingerprint


class TrackerApproval(UniversalBaseModel):
    action_id: typing_extensions.Annotated[
        RequiredActionId, FieldMetadata(alias="actionId"), pydantic.Field(alias="actionId")
    ]
    dupes: DupeAssessmentRef
    input_fingerprint: typing_extensions.Annotated[
        WorkflowFingerprint, FieldMetadata(alias="inputFingerprint"), pydantic.Field(alias="inputFingerprint")
    ]
    tracker_ids: typing_extensions.Annotated[
        typing.List[TrackerId], FieldMetadata(alias="trackerIds"), pydantic.Field(alias="trackerIds")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
