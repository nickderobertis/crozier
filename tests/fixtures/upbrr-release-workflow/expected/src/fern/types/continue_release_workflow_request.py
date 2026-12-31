

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .required_action_answer import RequiredActionAnswer
from .tracker_approval import TrackerApproval
from .upload_approval import UploadApproval
from .workflow_authority import WorkflowAuthority
from .workflow_goal import WorkflowGoal
from .workflow_intent import WorkflowIntent


class ContinueReleaseWorkflowRequest(UniversalBaseModel):
    answers: typing.Optional[typing.List[RequiredActionAnswer]] = None
    approval: typing.Optional[UploadApproval] = None
    authority: typing.Optional[WorkflowAuthority] = None
    goal: WorkflowGoal
    idempotency_key: typing_extensions.Annotated[
        str, FieldMetadata(alias="idempotencyKey"), pydantic.Field(alias="idempotencyKey")
    ]
    intent: WorkflowIntent
    tracker_approval: typing_extensions.Annotated[
        typing.Optional[TrackerApproval],
        FieldMetadata(alias="trackerApproval"),
        pydantic.Field(alias="trackerApproval"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
