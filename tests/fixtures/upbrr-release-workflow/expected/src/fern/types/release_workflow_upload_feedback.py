

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .release_workflow_upload_action_identity import ReleaseWorkflowUploadActionIdentity
from .release_workflow_upload_feedback_response import ReleaseWorkflowUploadFeedbackResponse


class ReleaseWorkflowUploadFeedback(UniversalBaseModel):
    action: ReleaseWorkflowUploadActionIdentity
    response: ReleaseWorkflowUploadFeedbackResponse

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
