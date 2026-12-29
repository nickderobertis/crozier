

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .metadata import Metadata
from .panel_review_review_type import PanelReviewReviewType
from .review_status import ReviewStatus


class PanelReview(UniversalBaseModel):
    """
    SKA review of a proposal by a panel.
    """

    metadata: typing.Optional[Metadata] = pydantic.Field(default=None)
    """
    The metadata of this Panel Review.
    """

    panel_id: typing.Optional[str] = None
    review_id: str
    cycle: typing.Optional[str] = None
    reviewer_id: str
    prsl_id: str
    comments: typing.Optional[str] = None
    src_net: typing.Optional[str] = None
    submitted_on: typing.Optional[dt.datetime] = None
    submitted_by: typing.Optional[str] = None
    status: typing.Optional[ReviewStatus] = None
    review_type: PanelReviewReviewType

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
