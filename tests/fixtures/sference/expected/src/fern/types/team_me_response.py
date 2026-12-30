

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .team_member_item import TeamMemberItem


class TeamMeResponse(UniversalBaseModel):
    id: str
    name: str
    email_domain: typing.Optional[str] = None
    role: str
    zero_data_retention_enabled: typing.Optional[bool] = None
    billing_mode: typing.Optional[str] = None
    agents_enabled: typing.Optional[bool] = None
    members: typing.Optional[typing.List[TeamMemberItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
