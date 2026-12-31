

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_project_members_response_members_item import GetProjectMembersResponseMembersItem


class GetProjectMembersResponse(UniversalBaseModel):
    members: typing.Optional[typing.List[GetProjectMembersResponseMembersItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
