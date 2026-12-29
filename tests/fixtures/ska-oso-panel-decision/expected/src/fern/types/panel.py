

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .metadata import Metadata
from .proposal_assignment import ProposalAssignment
from .reviewer_assignment import ReviewerAssignment


class Panel(UniversalBaseModel):
    metadata: typing.Optional[Metadata] = pydantic.Field(default=None)
    """
    The metadata of this Panel.
    """

    panel_id: str
    name: str
    cycle: typing.Optional[str] = None
    expiry_date: typing.Optional[dt.datetime] = None
    proposals: typing.Optional[typing.List[ProposalAssignment]] = None
    sci_reviewers: typing.Optional[typing.List[ReviewerAssignment]] = None
    tech_reviewers: typing.Optional[typing.List[ReviewerAssignment]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
