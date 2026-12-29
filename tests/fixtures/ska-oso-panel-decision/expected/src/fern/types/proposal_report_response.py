

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ProposalReportResponse(UniversalBaseModel):
    """
    Schema for proposal report response.
    """

    prsl_id: str
    title: str
    science_category: typing.Optional[str] = None
    proposal_status: str
    proposal_type: str
    cycle: str
    proposal_attributes: typing.List[str]
    array: str
    panel_id: typing.Optional[str] = None
    panel_name: typing.Optional[str] = None
    reviewer_id: typing.Optional[str] = None
    reviewer_status: typing.Optional[str] = None
    review_status: typing.Optional[str] = None
    conflict: typing.Optional[bool] = None
    review_id: typing.Optional[str] = None
    review_rank: typing.Optional[int] = None
    comments: typing.Optional[str] = None
    decision_id: typing.Optional[str] = None
    assigned_proposal: typing.Optional[str] = None
    recommendation: typing.Optional[str] = None
    decision_status: typing.Optional[str] = None
    panel_rank: typing.Optional[int] = None
    panel_score: typing.Optional[float] = None
    review_submitted_on: typing.Optional[str] = None
    decision_on: typing.Optional[str] = None
    review_type: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
