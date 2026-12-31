

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .operation_lifecycle import OperationLifecycle
from .required_action import RequiredAction
from .tracker_id import TrackerId
from .upload_eligibility import UploadEligibility
from .upload_skip_reason import UploadSkipReason
from .workflow_disposition import WorkflowDisposition
from .workflow_exact_refs import WorkflowExactRefs
from .workflow_failure import WorkflowFailure
from .workflow_goal import WorkflowGoal


class TrackerLaneOutcome(UniversalBaseModel):
    display_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="displayName"), pydantic.Field(alias="displayName")
    ] = None
    disposition: WorkflowDisposition
    failures: typing.Optional[typing.List[WorkflowFailure]] = None
    goal: typing.Optional[WorkflowGoal] = None
    lifecycle: OperationLifecycle
    refs: WorkflowExactRefs
    required_actions: typing_extensions.Annotated[
        typing.Optional[typing.List[RequiredAction]],
        FieldMetadata(alias="requiredActions"),
        pydantic.Field(alias="requiredActions"),
    ] = None
    retryable: bool
    tracker_id: typing_extensions.Annotated[
        TrackerId, FieldMetadata(alias="trackerId"), pydantic.Field(alias="trackerId")
    ]
    upload_eligibility: typing_extensions.Annotated[
        typing.Optional[UploadEligibility],
        FieldMetadata(alias="uploadEligibility"),
        pydantic.Field(alias="uploadEligibility"),
    ] = None
    upload_skip_detail: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="uploadSkipDetail"), pydantic.Field(alias="uploadSkipDetail")
    ] = None
    upload_skip_reason: typing_extensions.Annotated[
        typing.Optional[UploadSkipReason],
        FieldMetadata(alias="uploadSkipReason"),
        pydantic.Field(alias="uploadSkipReason"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
