

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .abuseiam_video_reviewer_type import AbuseiamVideoReviewerType


class AbuseiamVideoReviewer(UniversalBaseModel):
    """
    Information about video reviewers.
    """

    type: typing.Optional[AbuseiamVideoReviewerType] = None
    username: typing.Optional[str] = pydantic.Field(default=None)
    """
    The username of the person doing the video review.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
