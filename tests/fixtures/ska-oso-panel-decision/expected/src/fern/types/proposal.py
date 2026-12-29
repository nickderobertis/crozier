

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .info import Info
from .metadata import Metadata
from .proposal_status import ProposalStatus


class Proposal(UniversalBaseModel):
    """
    Proposal: Represents an astronomy proposal.
    """

    prsl_id: typing.Optional[str] = None
    status: typing.Optional[ProposalStatus] = None
    submitted_on: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The date and time the proposal was submitted.
    """

    submitted_by: typing.Optional[str] = pydantic.Field(default=None)
    """
    User id of the user that submitted the proposal
    """

    investigator_refs: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    IDs of the investigators that have accepted involvement in the proposal.
    """

    metadata: typing.Optional[Metadata] = pydantic.Field(default=None)
    """
    The metadata of this Proposal.
    """

    cycle: str = pydantic.Field()
    """
    The cycle to which validation standards are applied
    """

    info: Info = pydantic.Field()
    """
    The information of the Proposal.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
