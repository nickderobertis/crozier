

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .metadata import Metadata
from .panel_review_status import PanelReviewStatus
from .recommendation import Recommendation


class PanelDecision(UniversalBaseModel):
    metadata: typing.Optional[Metadata] = pydantic.Field(default=None)
    """
    The metadata of this Panel Decision.
    """

    cycle: typing.Optional[str] = None
    decision_id: str
    panel_id: str
    prsl_id: str
    score: typing.Optional[float] = None
    rank: typing.Optional[int] = None
    recommendation: typing.Optional[Recommendation] = None
    status: typing.Optional[PanelReviewStatus] = None
    excluded_from_decision: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
