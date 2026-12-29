

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .proposal_permissions import ProposalPermissions
from .proposal_role import ProposalRole


class ProposalAccessByProposalResponse(UniversalBaseModel):
    prsl_id: typing.Optional[str] = None
    role: ProposalRole
    permissions: typing.List[ProposalPermissions] = pydantic.Field()
    """
    Permissions granted to this user for this proposal.
    """

    access_id: str
    user_id: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
