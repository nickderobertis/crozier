

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_organization_members_response_members_item import GetOrganizationMembersResponseMembersItem


class GetOrganizationMembersResponse(UniversalBaseModel):
    members: typing.Optional[typing.List[GetOrganizationMembersResponseMembersItem]] = pydantic.Field(default=None)
    """
    List of members belonging to the organization
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
