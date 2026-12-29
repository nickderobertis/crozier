

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .proposal_out_state import ProposalOutState


class ProposalOut(UniversalBaseModel):
    """
    Data related to Proposal.
    """

    proposal_id: typing.Optional[str] = None
    issuer_id: typing.Optional[str] = None
    state: ProposalOutState
    timestamp: dt.datetime
    properties: typing.Dict[str, typing.Any]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
