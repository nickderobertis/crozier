

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .organization_invitation import OrganizationInvitation


class OrganizationInvitations(UniversalBaseModel):
    data: typing.List[OrganizationInvitation]
    total_count: int = pydantic.Field()
    """
    Total number of organization invitations
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
