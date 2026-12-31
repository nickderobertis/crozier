

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .submit_feedback_response_feedback import SubmitFeedbackResponseFeedback


class SubmitFeedbackResponse(UniversalBaseModel):
    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Feedback ID
    """

    feedback: typing.Optional[SubmitFeedbackResponseFeedback] = pydantic.Field(default=None)
    """
    Type of feedback
    """

    feedback_reason: typing.Optional[str] = pydantic.Field(default=None)
    """
    Reason for the feedback
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
