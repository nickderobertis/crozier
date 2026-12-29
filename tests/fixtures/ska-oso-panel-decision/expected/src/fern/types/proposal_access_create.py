

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .metadata import Metadata
from .proposal_permissions import ProposalPermissions
from .proposal_role import ProposalRole


class ProposalAccessCreate(UniversalBaseModel):
    metadata: typing.Optional[Metadata] = pydantic.Field(default=None)
    """
    The metadata of this Proposal access.
    """

    access_id: typing.Optional[str] = None
    prsl_id: str
    user_id: str
    role: ProposalRole
    permissions: typing.Optional[typing.List[ProposalPermissions]] = pydantic.Field(default=None)
    """
    Permissions granted to this user for this proposal.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
