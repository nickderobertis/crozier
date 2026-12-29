

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .abuseiam_manual_review_tool import AbuseiamManualReviewTool
from .abuseiam_manual_reviewer_info import AbuseiamManualReviewerInfo


class AbuseiamManualReviewEvaluationInfo(UniversalBaseModel):
    """
    Relevant information for manual review evaluations.
    """

    reviewer: typing.Optional[AbuseiamManualReviewerInfo] = pydantic.Field(default=None)
    """
    Reviewer performing the manual review.
    """

    tool: typing.Optional[AbuseiamManualReviewTool] = pydantic.Field(default=None)
    """
    Tool used to perform the manual review.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
