

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .integration import Integration
from .simple_user import SimpleUser
from .team import Team


class ProtectedBranchRequiredPullRequestReviewsDismissalRestrictions(UniversalBaseModel):
    url: str
    users_url: str
    teams_url: str
    users: typing.List[SimpleUser]
    teams: typing.List[Team]
    apps: typing.Optional[typing.List[Integration]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
